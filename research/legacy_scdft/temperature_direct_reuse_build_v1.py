"""Fresh workspace/locality direct native build; no material runtime adoption."""
import json
import math
from pathlib import Path
import re
import shlex
import subprocess
import sys

from compact_tile_material import accepted
from fetch_public_response_inputs import digest
from inverse_material_run import check_pins, identity, require

R = Path(__file__).resolve().parent
MAKEFILES = ('temperature_direct_reuse_native_v1.mk', 'portable_gap/operator_compile_reuse_v1.mk',
             'portable_gap/cache_qualification_reuse_v1.mk', 'public_response_probe.mk')


def sources(phase):
    if phase != 'direct-reuse-v1':
        raise ValueError('Unknown 2 K direct pass')
    local = ('temperature_compact_driver', 'temperature_residual_candidate', 'reduced_nonlinear_core',
             'direct_point_input_v1', 'direct_projection_v1')
    shared = ('native_rotation', 'slab_operator', 'cached_kel', 'cached_phonon', 'tiled_operator',
              'tc_native_oracle', 'native_coefficients', 'streamed_coulomb', 'saved_coulomb',
              'native_state_io', 'cache_qualification')
    result = {name+'.o': R/(name+'.f90') for name in local}
    result.update({name+'.o': R/'portable_gap'/(name+'.f90') for name in shared})
    result.update({name+'.o': R/'portable_gap'/(name+'.c') for name in ('hash_stream', 'hash_pipe')})
    result['cached_kel.o'] = R/'portable_gap/cached_kel_workspace_v1.f90'
    result['direct_projection_v1.o'] = R/'direct_projection_reuse_v1.f90'
    result['full_nonlinear_probe.o'] = R/'direct_projection_native_pass_v1.f90'
    return result


def parent(manifest, result):
    m, r, pins = accepted(manifest, result, 'inverse', 'temperature-inverse-readback.json')
    errors = r['independent_action_max_errors']; bounds = r['independent_action_bounds']
    if (r['temperature_kelvin'] != 2 or r['rank'] != 58 or len(errors) != 1 or len(bounds) != 1
            or len(r['compact_state']['small_inverse_two_sided_max_errors']) != 2
            or any(not math.isfinite(x) for x in (*errors, *bounds))
            or not 0 <= errors[0] <= bounds[0] or r['compact_state']['active_states'] != 134807
            or any(not math.isfinite(x) or not 0 <= x <= 1e-10
                   for x in r['compact_state']['small_inverse_two_sided_max_errors'])):
        raise ValueError('Unqualified matched inverse build parent')
    full = Path(m['source_manifest']); require(pins, (full,))
    return Path(json.loads(full.read_text())['qe_root']), pins


def stage(manifest, result, destination, phase='direct-reuse-v1'):
    selected = sources(phase)
    root = Path(destination).absolute()
    if root.exists():raise ValueError('Fresh 2 K direct build root required')
    mp, rp = Path(manifest).absolute(), Path(result).absolute()
    qe, pins = parent(mp, rp); pins = dict(pins)
    configured = {}
    for line in (qe/'make.inc').read_text().splitlines():
        match = re.fullmatch(r'(MPIF90|CC|LD)\s*=\s*(/\S+)\s*', line)
        if match:configured[match[1]] = Path(match[2])
    if set(configured) != {'MPIF90', 'CC', 'LD'}:
        raise ValueError('Expected pinned absolute configured compiler paths')
    for path in (mp, rp, Path(__file__).resolve(), *(R/name for name in MAKEFILES),
                 *selected.values(), R/'macos_native_guard_v2.py', qe/'make.inc',
                 Path(sys.executable), Path(sys.executable).resolve(),
                 *(p for tool in configured.values() for p in (tool, tool.resolve()))):
        item = identity(path)
        if str(path) in pins and pins[str(path)] != item:raise ValueError('Conflicting 2 K direct build source')
        pins[str(path)] = item
    m = dict(cwd=str(root), command=[sys.executable, str(Path(__file__).resolve())],
             inverse_manifest=str(mp), inverse_result=str(rp), qe_root=str(qe), phase=phase,
             files=list(pins.values()), guard_seconds=60, launch_normal_seconds=120,
             group_rss_cap_bytes=3221225472, guard_source_sha256=digest(R/'macos_native_guard_v2.py'),
             scope=__doc__, material_runtime_qualified=False)
    check_pins(m); root.mkdir(parents=True)
    (root/'run-manifest.json').write_text(json.dumps(m, indent=2)+'\n')
    return m


def plan_check(plan, pins, phase, qe):
    expected = sources(phase); compiled = {}; links = {}
    for line in plan.splitlines():
        tokens = shlex.split(line)
        if not tokens or '-o' not in tokens or any('Accelerate' in t or t == '-framework' for t in tokens):
            raise ValueError('Unexpected 2 K direct build command')
        require(pins, (Path(tokens[0]),))
        target = tokens[tokens.index('-o')+1]
        if '-c' in tokens:
            source = Path(tokens[tokens.index('-c')+1]); require(pins, (source,))
            if target in compiled or expected.get(target) != source:
                raise ValueError('Unexpected or duplicate 2 K direct source/object')
            if source.suffix == '.f90' and (
                    any(flag not in tokens for flag in ('-O2', '-ffp-contract=off', '-fcheck=all'))
                    or any(flag in tokens for flag in ('-Ofast', '-ffast-math', '-fassociative-math',
                        '-funsafe-math-optimizations', '-ffp-contract=fast', '-ffp-contract=on', '-fno-signed-zeros'))):
                raise ValueError('Direct projection requires strict binary64 rounding flags')
            compiled[target] = source
        else:
            if target not in ('temperature-direct-projection.x', 'cache-qualification.x') or target in links:
                raise ValueError('Unexpected 2 K direct executable')
            for token in tokens:
                if token.endswith('.a'):require(pins, (Path(token),))
            objects = [token for token in tokens if token.endswith('.o')]
            wanted = set(expected)-{'cache_qualification.o'} if target == 'temperature-direct-projection.x' else {
                'cached_kel.o', 'cached_phonon.o', 'cache_qualification.o'}
            if len(objects) != len(wanted) or set(objects) != wanted:
                raise ValueError('Different 2 K direct link objects')
            reference = Path(qe).parent/'lapack-build/lib'
            if any(str(reference/name) not in tokens for name in ('liblapack.a', 'libblas.a')):
                raise ValueError('Missing pinned reference BLAS/LAPACK')
            links[target] = tokens
    if compiled != expected or set(links) != {'temperature-direct-projection.x', 'cache-qualification.x'}:
        raise ValueError('Incomplete fresh 2 K direct build plan')
    return len(compiled)


def run(root):
    root = Path(root).absolute(); mp = root/'run-manifest.json'; before = mp.read_bytes(); m = json.loads(before)
    if (Path.cwd() != root or m['cwd'] != str(root)
            or m['command'] != [sys.executable, str(Path(__file__).resolve())]
            or m['guard_seconds'] != 60 or m['launch_normal_seconds'] != 120
            or m['group_rss_cap_bytes'] != 3221225472 or m['phase'] != 'direct-reuse-v1'
            or m['guard_source_sha256'] != digest(R/'macos_native_guard_v2.py')):raise ValueError('Different 2 K direct build owner/limits')
    if any(p.suffix in ('.o', '.mod', '.x') or p.name in ('build-plan.txt', 'native-direct-build-result.json')
           for p in root.iterdir()):raise ValueError('Fresh 2 K direct build outputs required')
    pins = check_pins(m); qe, closure = parent(m['inverse_manifest'], m['inverse_result'])
    if str(qe) != m['qe_root'] or any(pins.get(k) != v for k, v in closure.items()):
        raise ValueError('Different matched 2 K build closure')
    require(pins, (Path(__file__).resolve(), *(R/name for name in MAKEFILES), *sources(m['phase']).values(), qe/'make.inc'))
    command = ['/usr/bin/make', '-f', str(R/'temperature_direct_reuse_native_v1.mk'), 'RESEARCH='+str(R),
               'QE_ROOT='+str(qe), 'temperature-direct-projection.x', 'cache-qualification.x']
    plan = subprocess.check_output([command[0], '-n', *command[1:]], cwd=root, text=True)
    count = plan_check(plan, pins, m['phase'], qe)
    (root/'build-plan.txt').write_text(plan)
    built = subprocess.run(command, cwd=root, text=True, capture_output=True, check=True)
    print(built.stdout, end='', flush=True); print(built.stderr, end='', file=sys.stderr, flush=True)
    if built.stdout != plan:raise ValueError('2 K direct console differs from fresh build plan')
    if {p.name for p in root.glob('*.o')} != set(sources(m['phase'])):
        raise ValueError('Different 2 K direct object closure')
    cache = subprocess.check_output([str(root/'cache-qualification.x')], cwd=root, text=True)
    if not re.fullmatch(r'\s*CACHE_QUALIFICATION_PASS checks=902\s*', cache):
        raise ValueError('Incomplete 2 K direct cache controls')
    check_pins(m)
    if before != mp.read_bytes():raise ValueError('Changed 2 K direct build manifest')
    report = dict(terminal_guard_pass=False, inputs_unchanged=True, manifest_sha256=digest(mp),
                  phase=m['phase'], fresh_compile_count=count, build_plan_matches_console=True,
                  cache_checks=902, cache_all_bitwise_equal=True, historical_custom_objects_used=False,
                  material_runtime_qualified=False, full_space_conditioning_verified=False,
                  outputs={p.name:identity(p) for p in sorted(root.iterdir())
                           if p.suffix in ('.o', '.mod', '.x') or p.name == 'build-plan.txt'})
    (root/'native-direct-build-result.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report), flush=True)
    return report


if __name__ == '__main__':run(Path.cwd())
