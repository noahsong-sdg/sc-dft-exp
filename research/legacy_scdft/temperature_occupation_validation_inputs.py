"""Bind full validation to an accepted screen with no sampled rejection."""
import json
from pathlib import Path

from compact_tile_material import accepted
from inverse_material_run import identity,require
from temperature_residual_witness import evaluate


def nonrejection(manifest,pins):
    qm,qr,closure=accepted(manifest['qualification_manifest'],manifest['qualification_result'],
                           'residual','temperature-residual-readback.json')
    keys=('candidate_manifest','candidate_result','oracle_manifest','oracle_result','context_sha256','qe_root')
    if (qm['phase']!='qualification' or qr['direct_split_bitwise_equal'] is not True
            or any(qm[key]!=manifest[key] for key in keys)
            or any(pins.get(k)!=v for k,v in closure.items())):
        raise ValueError('Different accepted validation screen')
    path=Path(manifest['witness_result']);require(pins,(path,))
    recorded=json.loads(path.read_text())
    observed=evaluate(manifest['qualification_manifest'],manifest['qualification_result'])
    if (observed['candidate_rejected'] is not False
            or any(recorded.get(k)!=v for k,v in observed.items())):
        raise ValueError('Different measured validation non-rejection')
    inputs={item['path']:item for item in recorded['inputs']}
    expected=(Path(manifest['qualification_manifest']),Path(manifest['qualification_result']),
              Path(__file__).with_name('temperature_residual_witness.py'))
    if len(inputs)!=len(recorded['inputs']):raise ValueError('Duplicate validation input')
    for source in expected:
        if inputs.get(str(source))!=identity(source):raise ValueError('Stale validation input')
    require(pins,expected)
    return qm,observed
