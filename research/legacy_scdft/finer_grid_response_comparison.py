"""Frozen-gap response-grid/interpolation sensitivity, not a new SCDFT solution."""
import argparse
import array
from bisect import bisect_left
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import resource
import time

from provisional_response_comparison import (ROOT, constant_gap, energy_isotropic_gap,
    native_arrays, read_assignment, read_pair, response)
from compact_response_inputs import load


def interpolate(nodes, x, method):
    """Return signed gap and provenance; constant endpoint extension is explicit."""
    xs, gs = nodes
    j = bisect_left(xs, x)
    if j < len(xs) and xs[j] == x:
        return gs[j], 'exact'
    if len(xs) == 1:
        return gs[0], 'single-anchor-extension'
    if j == 0 or j == len(xs):
        return gs[0 if j == 0 else -1], 'endpoint-extension'
    if method == 'nearest':
        return gs[j-1 if x-xs[j-1] <= xs[j]-x else j], 'interior'
    if method != 'linear':
        raise ValueError('Unknown interpolation method')
    t = (x-xs[j-1])/(xs[j]-xs[j-1])
    return (1-t)*gs[j-1]+t*gs[j], 'interior'


def curves(counts, state, gap):
    groups = defaultdict(list)
    for side, count in enumerate(counts[:2]):
        for i in range(side*counts[2], side*counts[2]+count):
            groups[side, state['kindx'][i], state['bindx'][i]].append((state['xi'][i], gap[i]))
    result = {}
    for key, nodes in groups.items():
        nodes.sort();xs, gs = zip(*nodes)
        if len(set(xs)) != len(xs):
            raise ValueError('Duplicate source energy within cell/band/shift')
        result[key] = array.array('d',xs), array.array('d',gs)
    return result


def transfer(source, counts, state, method):
    gap = array.array('d', [0.])*(2*counts[2]);flags = ['padding']*len(gap)
    for side, count in enumerate(counts[:2]):
        for i in range(side*counts[2], side*counts[2]+count):
            key = side, state['kindx'][i], state['bindx'][i]
            if key not in source:
                raise ValueError('New cell/band/shift has no gap curve')
            gap[i], flags[i] = interpolate(source[key], state['xi'][i], method)
    return gap, flags


def target_rows(cache):
    dims, physical, raw, avg = read_pair(cache)
    counts, assignment_physical, state, _, _ = read_assignment(cache)
    # The reader returns boxed scalar tuples; retain only compact native arrays.
    state = {name:array.array('i' if name in ('kindx','bindx') else 'd',values)
             for name,values in state.items()}
    nx, first, last, cells, _ = dims;bands = last-first+1
    if physical[:2] != assignment_physical or nx != counts[3] or cells != counts[4]:
        raise ValueError('Cache/assignment geometry mismatch')
    groups = defaultdict(list)
    for side, count in enumerate(counts[:2]):
        for i in range(side*counts[2], side*counts[2]+count):
            groups[side, state['kindx'][i], state['bindx'][i]].append(i)
    rows = []
    for (side, cell, band), indices in groups.items():
        off = nx*((band-first)+bands*(cell-1+cells*side)) if first <= band <= last else None
        labels = [j for j in range(nx) if avg['dos'][off+j] > 1e-12] if off is not None else []
        if len(labels) >= 2:
            lookup = {state['xi'][i]: i for i in indices}
            if len(lookup) != len(indices) or set(lookup) != {raw['xi0'][j] for j in labels}:
                raise ValueError('Target energy/support mismatch')
            for j in labels:
                i = lookup[raw['xi0'][j]];k = off+j
                if not math.isclose(state['dk'][i],avg['dos'][k]*raw['dx0'][j],rel_tol=64*2.220446049250313e-16):
                    raise ValueError('Target quadrature mismatch')
                rows.append((side,i,state['xi'][i],raw['dx0'][j]*raw['second'][k]/physical[0]**2,
                             raw['dx0'][j]*raw['curvature'][k]/physical[0]**2))
        else:
            if len(indices) != 1:
                raise ValueError('Changed single-state branch')
            i = indices[0]
            rows.append((side,i,state['xi'][i],state['dk'][i]*(state['dxq'][i]/physical[0])**2,
                         state['dk'][i]*state['d2xq'][i]/physical[0]**2))
    if len(rows) != sum(counts[:2]):
        raise ValueError('Incomplete target support')
    return counts, state, rows, physical


def run():
    start = time.perf_counter();pins = {}
    def verify(path, digest):
        path = Path(path)
        with path.open('rb') as stream:
            actual = hashlib.file_digest(stream, 'sha256').hexdigest()
        if actual != digest:
            raise ValueError('Changed input: '+str(path))
        pins[str(path)] = dict(sha256=actual, bytes=path.stat().st_size)
    for name in ('compact_response_2k001_result.json','rank51_response_replay001_result.json',
                 'public_indexed_fourth_response48_result.json','public_indexed_fourth_response64_result.json'):
        r = json.loads((ROOT/name).read_text())
        for path, digest in r['sha256'].items():
            if path not in pins:
                verify(path,digest)
    control = json.loads((ROOT/'nested_velocity_control32_001_result.json').read_text())
    for item in control['outputs'].values():
        verify(item['path'],item['sha256'])
    previous = json.loads((ROOT/'provisional_response_comparison003_result.json').read_text())
    old_counts, old_state = native_arrays(ROOT/'raw/fresh-gap-init-001')
    gap2, checked = load(ROOT/'raw/temperature-inverse-2k-001/compact-state.bin',ROOT/'raw/fresh-gap-init-001')
    gap8 = array.array('d');gap8.frombytes((ROOT/'raw/portable-reduced-gap-004/reduced-gap.bin').read_bytes())
    sources = []
    for temperature, gap, beta in ((2.,gap2,checked['beta']),(8.05,gap8,19613.355577892344)):
        iso = energy_isotropic_gap(old_state['xi'],gap,old_state['dk'])
        active = [i for side,count in enumerate(old_counts[:2]) for i in range(side*old_counts[2],side*old_counts[2]+count)]
        const = constant_gap([old_state['xi'][i] for i in active],[gap[i] for i in active],[old_state['dk'][i] for i in active],beta)
        sources.append((temperature,beta,curves(old_counts,old_state,gap),curves(old_counts,old_state,iso),const))
    results = []
    for grid, cache in ((32,'nested-velocity-control32-001'),(48,'public-indexed-fourth-response48-001'),(64,'public-indexed-fourth-response64-001')):
        counts,state,rows,physical = target_rows(ROOT/'raw'/cache)
        if counts[4:] != [512,1,26] or physical[1:] != [122.17535992426924,1e-12,0.,0.]:
            raise ValueError('Changed angular/band/direction/volume conventions')
        for temperature,beta,aniso_source,iso_source,const in sources:
            for method in ('linear','nearest'):
                gap, flags = transfer(aniso_source,counts,state,method)
                iso, iso_flags = transfer(iso_source,counts,state,method)
                if flags != iso_flags:
                    raise ValueError('Mismatched paired transfer support')
                recomputed_iso = energy_isotropic_gap(state['xi'],gap,state['dk'])
                per_shift_iso = energy_isotropic_gap(state['xi'],gap,state['dk'],counts[2])
                supported = [f in ('exact','interior','padding') for f in flags]
                trimmed_gap = array.array('d',(g if ok else 0. for g,ok in zip(gap,supported)))
                trimmed_iso = array.array('d',(g if ok else 0. for g,ok in zip(iso,supported)))
                cases = {name:response(rows,g,beta,physical[1]) for name,g in
                         [('anisotropic',gap),('transported-energy-isotropic',iso),
                          ('recomputed-energy-isotropic',recomputed_iso),('recomputed-per-shift-isotropic',per_shift_iso),
                          ('constant-fixed',const),('aniso-supported-only',trimmed_gap),('iso-supported-only',trimmed_iso),('zero-gap',0.)]}
                if grid == 32:
                    old = next(x for x in previous['results'] if x['velocity']=='32-fourth' and x['temperature_kelvin']==temperature)
                    for a,b in zip(cases['anisotropic'],old['response_code_units']['anisotropic']):
                        if abs(a-b) > 2e-14*max(abs(a),abs(b)):
                            raise ValueError('Coarse-node/response recovery failed')
                    for a,b in zip(cases['transported-energy-isotropic'],old['response_code_units']['energy-isotropic-rms']):
                        if abs(a-b) > 2e-14*max(abs(a),abs(b)):
                            raise ValueError('Coarse isotropic recovery failed')
                statistics = []
                for side,count in enumerate(counts[:2]):
                    indices = range(side*counts[2],side*counts[2]+count)
                    statistics.append(dict(all_states=dict(Counter(flags[i] for i in indices)),
                        within10kBT=dict(Counter(flags[i] for i in indices if abs(beta*state['xi'][i])<=10))))
                contrasts = {name:[(a-b)/b for a,b in zip(cases['anisotropic'],cases[name])]
                             for name in ('transported-energy-isotropic','recomputed-energy-isotropic','recomputed-per-shift-isotropic','constant-fixed')}
                trimmed_contrast = [(a-b)/b for a,b in zip(cases['aniso-supported-only'],cases['iso-supported-only'])]
                results.append(dict(grid=grid,temperature_kelvin=temperature,interpolation=method,
                    response_code_units=cases,relative_contrasts=contrasts,
                    supported_only_relative_contrast=trimmed_contrast,transfer_statistics=statistics))
        del rows,state
    return dict(scope='Frozen-field electronic response-grid/interpolation sensitivity; not interaction-grid convergence or physical accuracy',
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),inputs=pins,results=results,
        extension_policy='Signed within-cell/band/shift interpolation; nearest endpoint outside source interval; single anchors extended constantly. Supported-only control sets all extensions to zero for BOTH fields.',
        primary_reference='Transport the SAME coarse energy-isotropized field; do not refit its RMS on each target grid. Recomputed references are separate definition controls.',
        new_native_kernel_calls=0,physical_response_verified=False,conditioned_gap_error_bounded=False,
        interpolation_difference_is_error_bound=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__);parser.add_argument('output',type=Path);args=parser.parse_args()
    if args.output.exists():raise SystemExit('Fresh output required')
    args.output.write_text(json.dumps(run(),indent=2,allow_nan=False)+'\n')
