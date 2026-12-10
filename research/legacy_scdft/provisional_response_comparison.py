"""Read-only, fixed-input feasibility comparison; no physical accuracy claim."""
import argparse
import array
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import resource
import time

from anisotropic_moment_analysis import coefficients, native_arrays, read_assignment, read_pair
from compact_response_inputs import load

ROOT = Path(__file__).resolve().parent


def constant_gap(xi, gap, weight, beta, window=1., rms=True):
    selected = [(abs(g), w) for x, g, w in zip(xi, gap, weight)
                if abs(beta*x) <= window and w > 0]
    total = math.fsum(w for _, w in selected)
    if not selected or total <= 0:
        raise ValueError('Empty positive-weight thermal gap window')
    value = math.fsum(w*(g*g if rms else g) for g, w in selected)/total
    return math.sqrt(value) if rms else value



def energy_isotropic_gap(xi, gap, weight, split=None):
    """Preserve the energy profile; pool positive-weight gap squares at exact xi.

    Unique-energy single states stay unchanged; no new gap interpolation.
    """
    groups = defaultdict(list)
    for i, (x, g, w) in enumerate(zip(xi, gap, weight)):
        if w > 0:
            groups[(i//split if split else 0, x)].append((g, w))
    values = {x: math.sqrt(math.fsum(w*g*g for g,w in rows)/math.fsum(w for _,w in rows))
              for x, rows in groups.items()}
    return array.array('d', [values.get((i//split if split else 0, x), abs(g)) for i,(x,g) in enumerate(zip(xi,gap))])


def response(rows, gap, beta, volume, scale=1.):
    # Rows retain both shifted estimates separately: (padded state, xi, v2, curv).
    terms = [[], []]
    for side, i, xi, v2, curv in rows:
        g = (gap if isinstance(gap, (int, float)) else gap[i])*scale
        t, h = (0., 0.) if g == 0 else coefficients(xi, g, beta)
        terms[side].append((t*v2+h*curv)/volume)
    return [math.fsum(values) for values in terms]


def mapped_rows(cache, counts, state):
    dims, physical, raw, averaged = read_pair(cache)
    _, _, assigned, _, _ = read_assignment(cache)
    nx, first, last, cells, _ = dims
    bands = last-first+1
    groups = defaultdict(list)
    for side, count in enumerate(counts[:2]):
        for i in range(side*counts[2], side*counts[2]+count):
            groups[side, state['kindx'][i], state['bindx'][i]].append(i)
    rows = []
    for (side, cell, band), indices in groups.items():
        offset = nx*((band-first)+bands*(cell-1+cells*side)) if first <= band <= last else None
        labels = [j for j in range(nx) if averaged['dos'][offset+j] > 1e-12] if offset is not None else []
        if len(labels) >= 2:
            by_energy = {state['xi'][i]: i for i in indices}
            if len(by_energy) != len(indices) or set(by_energy) != {raw['xi0'][j] for j in labels}:
                raise ValueError('Changed resolved support')
            for j in labels:
                i = by_energy[raw['xi0'][j]];k = offset+j
                expected = averaged['dos'][k]*raw['dx0'][j]
                if not math.isclose(expected, state['dk'][i], rel_tol=64*2.220446049250313e-16, abs_tol=0):
                    raise ValueError('Changed resolved weights')
                rows.append((side, i, state['xi'][i], raw['dx0'][j]*raw['second'][k]/physical[0]**2,
                             raw['dx0'][j]*raw['curvature'][k]/physical[0]**2))
        else:
            if len(indices) != 1:
                raise ValueError('Changed single-state branch')
            i = indices[0]
            if assigned['xi'][i] != state['xi'][i] or assigned['dk'][i] != state['dk'][i]:
                raise ValueError('Changed single-state assignment')
            rows.append((side, i, state['xi'][i], assigned['dk'][i]*(assigned['dxq'][i]/physical[0])**2,
                         assigned['dk'][i]*assigned['d2xq'][i]/physical[0]**2))
    if len(rows) != sum(counts[:2]):
        raise ValueError('Incomplete state coverage')
    return rows, physical[1]


def run():
    started = time.perf_counter();pins = {}
    def verify(path, expected):
        path = Path(path)
        with path.open('rb') as stream:
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        if digest != expected:
            raise ValueError('Changed input: '+str(path))
        pins[str(path)] = dict(sha256=digest, bytes=path.stat().st_size)
    records = {}
    for name in ('compact_response_2k001_result.json', 'rank51_response_replay001_result.json',
                 'velocity_2k001_result.json', 'nested_velocity_rank51_replay001_result.json'):
        outer = json.loads((ROOT/name).read_text());r = outer.get('result', outer)
        records[name] = r
        for path, digest in r['sha256'].items():
            if path not in pins:
                verify(path, digest)
    control = json.loads((ROOT/'nested_velocity_control32_001_result.json').read_text())
    for item in control['outputs'].values():
        verify(item['path'], item['sha256'])
    prepare = ROOT/'raw/fresh-gap-init-001'
    counts, state = native_arrays(prepare)
    gap2, checked = load(ROOT/'raw/temperature-inverse-2k-001/compact-state.bin', prepare)
    gap8 = array.array('d')
    gap8.frombytes((ROOT/'raw/portable-reduced-gap-004/reduced-gap.bin').read_bytes())
    if len(gap8) != len(gap2):
        raise ValueError('Changed padded gap shape')
    active = [i for side, count in enumerate(counts[:2]) for i in range(side*counts[2], side*counts[2]+count)]
    results = []
    for label, cache in [('32-second', 'response-moment-cache-001'),
                         ('32-fourth', 'nested-velocity-control32-001'),
                         ('64-fourth-at32', 'nested-velocity-refine64-001')]:
        rows, volume = mapped_rows(ROOT/'raw'/cache, counts, state)
        for temperature, gap, beta in [(2., gap2, checked['beta']),
                (8.05, gap8, records['rank51_response_replay001_result.json']['beta'])]:
            xs, gs, ws = ([state['xi'][i] for i in active], [gap[i] for i in active], [state['dk'][i] for i in active])
            rms = constant_gap(xs, gs, ws, beta)
            mean = constant_gap(xs, gs, ws, beta, rms=False)
            wide = constant_gap(xs, gs, ws, beta, window=2.)
            iso = energy_isotropic_gap(state['xi'], gap, state['dk'])
            iso_side = energy_isotropic_gap(state['xi'], gap, state['dk'], counts[2])
            cases = {'energy-isotropic-rms-per-shift': response(rows, iso_side, beta, volume),
                     'energy-isotropic-rms': response(rows, iso, beta, volume),
                     'anisotropic': response(rows, gap, beta, volume),
                     'constant-rms-kBT': response(rows, rms, beta, volume),
                     'constant-mean-kBT': response(rows, mean, beta, volume),
                     'constant-rms-2kBT': response(rows, wide, beta, volume),
                     'aniso-gap-minus1pct': response(rows, gap, beta, volume, .99),
                     'aniso-gap-plus1pct': response(rows, gap, beta, volume, 1.01),
                     'zero-gap': response(rows, 0., beta, volume)}
            baseline = cases['anisotropic']
            # Reproduce independent previous end-to-end replay, not just a new plot.
            name = ('compact_response_2k001_result.json' if temperature == 2 else 'rank51_response_replay001_result.json')
            if label == '64-fourth-at32':
                name = 'velocity_2k001_result.json' if temperature == 2 else 'nested_velocity_rank51_replay001_result.json'
            if label != '32-fourth':
                old = [r['combined_raw_second'] for r in records[name]['grids']]
                if any(abs(a-b) > 2e-14*max(abs(a), abs(b)) for a,b in zip(baseline, old)):
                    raise ValueError('Baseline failed previous replay')
            results.append(dict(temperature_kelvin=temperature, velocity=label, beta=beta,
                constant_gap_mev=dict(rms_kBT=rms*13605.693122994, mean_kBT=mean*13605.693122994,
                                      rms_2kBT=wide*13605.693122994), response_code_units=cases,
                relative_anisotropic_minus_energy_isotropic=[(a-b)/b for a,b in zip(baseline,cases['energy-isotropic-rms'])],
                relative_anisotropic_minus_constant=[(a-b)/b for a,b in zip(baseline,cases['constant-rms-kBT'])]))
    return dict(scope='Exploratory frozen-band auxiliary-gap scalar current; not physical stiffness or 1% accuracy',
                energy_isotropic_definition='Positive-dk RMS gap pooled at each EXACT xi across cells/bands/both shifts; energy dependence preserved; unique-energy single states unchanged; not separately self-consistent',
                constant_definition='Positive-dk weighted RMS absolute gap pooled over both shifted estimates for |xi|<=kBT; imposed at every represented state; not a separately solved isotropic SCDFT state',
                results=results, inputs=pins, source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), conditioned_gap_error_bounded=False,
                physical_response_verified=False, new_native_kernel_calls=0,
                cost=dict(wall_s=time.perf_counter()-started, peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit('Fresh output required')
    args.output.write_text(json.dumps(run(), indent=2, allow_nan=False)+'\n')
