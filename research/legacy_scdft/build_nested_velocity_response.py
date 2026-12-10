"""Separate velocity-only response relink using qualified public QE libraries."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from fetch_public_response_inputs import digest
from inverse_material_run import identity
from nested_velocity_geometry import generate

RESEARCH=Path(__file__).resolve().parent


def build(parent, upstream, destination):
    parent,upstream,root=map(lambda p:Path(p).resolve(),(parent,upstream,destination))
    original=json.loads((parent/'build-result.json').read_text())
    exe=parent/'probe/velocity-moment-probe.x'
    if (original.get('point_capacity',0)<32**3 or original.get('executable')!=str(exe)
            or digest(exe)!=original.get('executable_sha256')):
        raise ValueError('Changed capacity-qualified parent')
    generated=generate(upstream.read_bytes())
    if root.exists():raise ValueError('Fresh nested response build required')
    qe=parent/'qe'
    paths=[parent/'build-result.json',upstream,qe/'make.inc',Path(__file__).resolve(),
           RESEARCH/'nested_velocity_probe.mk',RESEARCH/'nested_velocity_geometry.py',
           RESEARCH/'nested_velocity_input.f90',RESEARCH/'current_moment_geometry.py',
           RESEARCH/'velocity_moment_probe.f90',RESEARCH/'response_assignment_dump.f90']
    archives=sorted(parent.rglob('*.a'));modules=sorted(parent.rglob('*.mod'))
    if not archives or not modules:raise ValueError('Missing source-built libraries/modules')
    pins=[identity(p) for p in paths+archives+modules]
    root.mkdir();probe=root/'probe';probe.mkdir()
    geometry=probe/'current_geometry.f90';geometry.write_text(generated)
    command=[shutil.which('make'),'-f',str(RESEARCH/'nested_velocity_probe.mk'),
             'QE_ROOT='+str(qe),'velocity-moment-probe.x']
    with (root/'build.log').open('x') as log:
        subprocess.run(command,cwd=probe,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=120)
    if any(identity(item['path'])!=item for item in pins):
        raise ValueError('Changed nested response link input')
    executable=probe/'velocity-moment-probe.x'
    result=dict(executable=str(executable),executable_sha256=digest(executable),
                point_capacity=original['point_capacity'],command=command,cwd=str(probe),
                link_inputs=pins,link_inputs_unchanged=True,velocity_input_required=True,
                generated_geometry_sha256=digest(geometry),build_log_sha256=digest(root/'build.log'),
                coarse_curvature_unchanged=True,coarse_energies_unchanged=True,
                numerical_response_qualified=False,cold_start_build=False)
    (root/'build-result.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('parent','upstream','destination'):parser.add_argument(name,type=Path)
    print(json.dumps(build(**vars(parser.parse_args())),indent=2))
