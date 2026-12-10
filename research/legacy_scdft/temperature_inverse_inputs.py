"""Matched 2 K inverse inputs; no inverse or conditioning claim is made here."""
import array
import json
import math
from pathlib import Path

from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from inverse_material_run import identity, require
from temperature_candidate_readback import vector
from temperature_residual_readback import checkpoint, readback
from temperature_z_run import expected_beta


def derivative(x, gap, beta):
    """d/dgap of the normalized occupation; stable at x=gap=0.

    The exponential sech-squared expression is independent of subtracting
    tanh squared from one, which loses the low-temperature tail.
    """
    if not all(map(math.isfinite, (x, gap, beta))) or beta <= 0:
        raise ValueError('Invalid occupation derivative arguments')
    energy = math.hypot(x, gap)
    if energy == 0:
        return 1.
    denominator = beta/2 if x == 0 else math.tanh(beta*abs(x)/2)/abs(x)
    tail = math.exp(-beta*energy)
    result = ((x/energy)**2*math.tanh(beta*energy/2)/energy
              + beta/2*(gap/energy)**2*4*tail/(1+tail)**2)/denominator
    if not math.isfinite(result) or result < 0:
        raise ValueError('Invalid occupation derivative result')
    return result


def load(manifest, result):
    """Replay accepted full residual and bind its candidate, Z and basis.

    Returned closure must be pinned by the eventual run owner. Parent receipts
    and output hashes are checked through the existing accepted-parent path.
    No native sweep, inverse matrix or output files are produced.
    """
    m, recorded, pins = accepted(manifest, result, 'residual', 'temperature-residual-readback.json')
    cm, cr, candidate_pins = accepted(m['candidate_manifest'], m['candidate_result'],
                                    'candidate', 'temperature-candidate-readback.json')
    zm, zr, z_pins = accepted(m['oracle_manifest'], m['oracle_result'],
                             'temperatureoracle', 'temperature-oracle-readback.json')
    for closure in (candidate_pins, z_pins):
        if any(pins.get(path) != item for path, item in closure.items()):
            raise ValueError('Incomplete matched inverse parent closure')
    if (m.get('phase') != 'full' or recorded.get('full_native_residual_verified') is not True
            or cr.get('temperature_kelvin') != 2 or cr.get('reduced_candidate_verified') is not True
            or zr.get('temperature_kelvin') != 2 or zr.get('six_uncached_full_sums_bitwise_equal') is not True):
        raise ValueError('Unaccepted matched 2 K equilibrium inputs')
    root, candidate = Path(m['cwd']), Path(cm['cwd'])
    geometry = Path(zm['geometry_root'])
    completed_manifest = Path(zm['completed_manifest'])
    require(pins, (completed_manifest, Path(cm['preparation_manifest'])))
    completed = Path(json.loads(completed_manifest.read_text())['cwd'])
    publication = json.loads(Path(cm['preparation_manifest']).read_text())
    basis = Path(publication['output_root'])
    raw_preparation = basis/'occupation-preparation.json'
    require(pins, (raw_preparation, basis/'basis.meta', basis/'basis.bin'))
    if publication['raw_preparation'] != identity(raw_preparation):
        raise ValueError('Different published inverse preparation')
    prep = json.loads(raw_preparation.read_text())
    counts, state = native_arrays(geometry)
    n = 2*counts[2]
    dims = cr['dimensions']
    rank = dims[4]
    beta = expected_beta(2)
    bm = (basis/'basis.meta').read_text().splitlines()
    candidate_meta = (candidate/'temperature-candidate.meta').read_text().splitlines()
    if (dims != [*counts[:4], rank, 2] or not 1 <= rank <= 64
            or cr.get('context_sha256') != cm['context_sha256']
            or len(candidate_meta) != 7 or candidate_meta[3] != cm['context_sha256']
            or prep['geometry_root'] != str(geometry) or prep['context_sha256'] != cm['context_sha256']
            or len(bm) != 5 or bm[0] != 'tc-basis-v1' or list(map(int, bm[1].split())) != [n, rank]
            or float(bm[2]) != beta or bm[3] != cm['context_sha256']
            or list(map(int, bm[4].split())) != [counts[3], 10, 10, 2, *counts[:2]]
            or (basis/'basis.bin').stat().st_size != 16*n*rank):
        raise ValueError('Different matched inverse basis')
    observed = readback(root, geometry, completed, candidate, m['context_sha256'], 'full')
    if (observed['full_native_residual_verified'] is not True
            or any(recorded.get(key) != value for key, value in observed.items())):
        raise ValueError('Different independently replayed full residual')
    gap = vector(candidate/'temperature-candidate.bin', 2*rank+2*n)[2*rank:2*rank+n]
    z = vector(completed/'full-z.bin', n)
    saved = checkpoint(root/f'full/checkpoint-{counts[0]:06d}', m['context_sha256'], counts, counts[0])
    diagonal, residual = array.array('d'), array.array('d')
    for i, (x, delta, renorm, action) in enumerate(zip(state['xi'], gap, z, saved)):
        side, index = divmod(i, counts[2])
        if index >= counts[side]:
            if x != 0 or delta != 0 or action != 0:
                raise ValueError('Nonzero matched inverse padding')
            diagonal.append(0.); residual.append(0.)
        else:
            diagonal.append(derivative(x, delta, beta))
            residual.append(-action/(1+renorm)-delta)
    if not all(map(math.isfinite, residual)):
        raise ValueError('Nonfinite matched inverse residual')
    return dict(basis=basis/'basis.bin', counts=counts, rank=rank, beta=beta,
                operator_sha256=cm['context_sha256'], action_context_sha256=m['context_sha256'],
                gap=gap, xi=state['xi'], dk=state['dk'], z=z, diagonal=diagonal,
                residual=residual, pins=pins, residual_readback=observed)
