"""Small, single-threaded Mac self-consistency pilot with terminal receipts."""
import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time


def run_bounded(command, seconds, environment):
    started = time.monotonic()
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, env=environment, start_new_session=True)
    try:
        stdout, stderr = process.communicate(timeout=seconds)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        stdout, stderr = process.communicate()
        return dict(status='timeout',wall_seconds=time.monotonic()-started,
                    stdout=stdout,stderr=stderr)
    return dict(status='success' if process.returncode == 0 else 'failed',
                exit_code=process.returncode,wall_seconds=time.monotonic()-started,
                stdout=stdout,stderr=stderr)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stage', choices=['screening','near-critical','refinement'], default='screening')
    parser.add_argument('--output',type=Path,help='New receipt file; existing files are never overwritten.')
    arguments = parser.parse_args()
    stage = arguments.stage
    here = Path(__file__).parent
    name = {'screening':'meissner_pilot_results.json',
            'near-critical':'meissner_near_critical_results.json',
            'refinement':'meissner_refinement_results.json'}[stage]
    destination = arguments.output if arguments.output is not None else here/name
    if destination.exists():
        raise SystemExit('Existing receipts retained; choose a new result filename before another campaign.')
    environment = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
                       VECLIB_MAXIMUM_THREADS='1')
    results = dict(model='T/Tc=.2; kappa_GL=.7; clean spherical weak-coupling BCS',
                   wall_cap_seconds=150, runs=[])
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix='srf-meissner-') as directory:
        binary = Path(directory)/'meissner'
        build = run_bounded(['gfortran','-O2','-Wall','-Wextra','-fcheck=all',
                            str(here/'meissner_pilot.f90'),'-framework','Accelerate',
                            '-o',str(binary)],15,environment)
        results['build'] = build
        destination.write_text(json.dumps(results,indent=2)+'\n')
        if build['status'] != 'success':
            raise SystemExit('Build failed; receipt retained.')
        cases = {
            'screening':[(24,8,8,32,0,8),(32,8,8,32,.1,8),(32,8,8,32,.8,8),
                         (64,8,8,32,.8,8),(64,16,16,64,.8,8)],
            'near-critical':[(32,8,8,32,1.2,8),(32,8,8,32,1.5,8),(32,8,8,32,1.8,8)],
            'refinement':[(64,8,8,32,1.5,8),(96,8,8,32,1.5,12),
                          (64,8,8,64,1.5,8),(64,16,16,64,1.5,8)],
        }[stage]
        for case in cases:
            remaining = 150-(time.monotonic()-started)
            if remaining < 5:
                results['stop_reason'] = 'wall_cap'
                break
            run = run_bounded(['/usr/bin/time','-l',str(binary),*map(str,case)],
                              min(remaining,70),environment)
            run['case'] = case
            results['runs'].append(run)
            results['total_wall_seconds'] = time.monotonic()-started
            destination.write_text(json.dumps(results,indent=2)+'\n')
            print(json.dumps({key:run[key] for key in ['case','status','wall_seconds']}),flush=True)
            if run['status'] != 'success':
                results['stop_reason'] = run['status']
                break
    results['total_wall_seconds'] = time.monotonic()-started
    destination.write_text(json.dumps(results,indent=2)+'\n')


if __name__ == '__main__':
    main()
