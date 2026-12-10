"""Validate seventh occupation enrichment through its accepted rank57 full action."""
import json
import math
from pathlib import Path

from compact_tile_material import accepted
from inverse_material_run import check_pins, identity, require
from replay_temperature_occupation import replay
from temperature_occupation_parent_v6 import preparation as prior_preparation


def preparation(manifest, result):
    mp, rp = Path(manifest), Path(result)
    m, r = json.loads(mp.read_text()), json.loads(rp.read_text())
    root = Path(m['output_root'])
    raw = root/'occupation-preparation.json'
    if (m['schema'] != 'temperature-2K-streamed-occupation-preparation-v7'
            or m['created_after_execution'] is not True
            or m['raw_preparation'] != identity(raw) or r['raw_preparation'] != identity(raw)
            or r['output_root'] != str(root)
            or r['preparation_verified_for_candidate_trial'] is not True
            or r['not_a_native_guard_receipt'] is not True):
        raise ValueError('Different occupation preparation provenance')
    p = json.loads(raw.read_text())
    if any(r.get(k) != v for k, v in p.items()):
        raise ValueError('Changed published occupation preparation')
    for key, value in (('temperature_kelvin', 2), ('old_rank', 57), ('new_rank', 58),
                       ('guarded_native_seconds', 0)):
        if m[key] != value or p[key] != value:
            raise ValueError('Unregistered occupation preparation')
    pins = check_pins(m)
    rawpins = check_pins(p)
    if any(pins.get(k) != v for k, v in rawpins.items()):
        raise ValueError('Incomplete preparation closure')
    am, ar, closure = accepted(m['action_manifest'], m['action_result'],
                              'residual', 'temperature-residual-readback.json')
    if (p['action_manifest'] != m['action_manifest'] or p['action_result'] != m['action_result']
            or ar['full_native_action_computed'] is not True
            or ar['qualification_left_prefix_preserved'] is not True
            or ar['full_native_residual_verified'] is not False
            or ar['phase'] != 'full' or ar.get('validation_nonrejection',{}).get('candidate_rejected') is not False
            or am['candidate_manifest'] != p['candidate_manifest']
            or am['candidate_result'] != p['candidate_result']
            or am['qe_root'] != p['qe_root']
            or any(pins.get(k) != v for k, v in closure.items())):
        raise ValueError('Different accepted occupation action')
    cm, cr, candidate_pins = accepted(p['candidate_manifest'], p['candidate_result'],
                                      'candidate', 'temperature-candidate-readback.json')
    prior, _, prior_pins = prior_preparation(cm['preparation_manifest'], cm['preparation_result'])
    prior_root = json.loads(Path(cm['preparation_manifest']).read_text())['output_root']
    if (p['old_basis_root'] != prior_root or p['context_sha256'] != cm['context_sha256']
            or prior['context_sha256'] != cm['context_sha256'] or prior['new_rank'] != 57
            or cr['dimensions'][4] != 57 or cr['reduced_candidate_verified'] is not True
            or p['prior_preparation_manifest'] != cm['preparation_manifest']
            or p['prior_preparation_result'] != cm['preparation_result']
            or m['prior_preparation_manifest'] != p['prior_preparation_manifest']
            or m['prior_preparation_result'] != p['prior_preparation_result']
            or p['geometry_root'] != prior['geometry_root']
            or any(pins.get(k) != v for parent in (candidate_pins, prior_pins)
                   for k, v in parent.items())):
        raise ValueError('Different seventh occupation basis lineage')
    for name in ('basis.meta', 'basis.bin'):
        item = identity(root/name)
        if m['outputs'][name] != item or p['outputs'][name] != item:
            raise ValueError('Changed occupation output')
    observed = replay(root)
    recorded = r['independent_persisted_replay']
    for key, value in observed.items():
        if key not in ('wall_s', 'process_peak_rss_bytes') and recorded.get(key) != value:
            raise ValueError('Different independent occupation replay')
    if (not math.isfinite(p['new_direction_norm']) or abs(p['new_direction_norm']-1) > 1e-10
            or not math.isfinite(p['new_direction_old_basis_overlap'])
            or abs(p['new_direction_old_basis_overlap']) > 1e-10):
        raise ValueError('Unqualified occupation direction')
    check_pins(m)
    require({str(raw): m['raw_preparation']}, (raw,))
    pins.update({str(mp): identity(mp), str(rp): identity(rp), str(raw): identity(raw)})
    pins.update({str(root/name): identity(root/name) for name in ('basis.meta', 'basis.bin')})
    return p, observed, pins
