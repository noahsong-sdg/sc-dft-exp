"""Admit only the published scientific interruption, never a generic failed run."""
import json
import math
from pathlib import Path

from compact_tile_material import accepted
from inverse_material_run import check_pins, identity
from temperature_residual_readback import checkpoint

COUNTS=[66867,67940,67940,100]


def interruption(m):
    fullpath,stopfile=map(Path,(m['interrupted_manifest'],m['stop_result']))
    fm=json.loads(fullpath.read_text());root=Path(fm['cwd']);stop=json.loads(stopfile.read_text())
    pins=check_pins(fm);record=stop['stopped_full_run'];receipt=record['receipt']
    if (fullpath.read_bytes()!=(root/'run-manifest.json').read_bytes() or fm['phase']!='full'
            or fm['temperature_kelvin']!=2 or m['prefix_rows']!=16384
            or m['context_sha256']!=fm['context_sha256'] or stop['candidate_rejected'] is not True
            or record['classification']!='deliberate scientific early rejection; incomplete action'
            or receipt!=json.loads((root/'results/residual/receipt.json').read_text())
            or receipt['status']!='FAIL' or receipt['exit']!=-15 or receipt['error']!='RuntimeError: Native command exit -15'
            or receipt['cwd']!=str(root) or receipt['command']!=fm['command']
            or receipt['guard_source_sha256']!=fm['guard_source_sha256']
            or receipt['continuous_deadline_s']!=fm['guard_seconds']
            or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<fm['guard_seconds']
            or any(not 0<=receipt[k]<=fm['group_rss_cap_bytes'] for k in
                   ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='failed'
            or any(m[key]!=fm[key] for key in ('candidate_manifest','candidate_result','oracle_manifest','oracle_result',
                                               'qualification_manifest','qualification_result','qe_root'))):
        raise ValueError('Not the published bounded scientific interruption')
    artifacts={item['path']:item for item in record['artifacts']}
    if (len(artifacts)!=len(record['artifacts']) or set(artifacts)!={str(p) for p in root.rglob('*') if p.is_file()}
            or any(identity(path)!=item for path,item in artifacts.items())):
        raise ValueError('Changed interrupted artifacts')
    reason=json.loads((root/'EARLY_STOP_REASON.json').read_text())
    if (reason['threshold_Ry']!=1e-10 or abs(reason['residual_witness_Ry'])<=1e-10
            or reason['reason']!='Accepted pilot uncached full-left row rejects candidate; remaining rows cannot restore threshold compliance'):
        raise ValueError('Different interruption reason')
    qm,qr,qclosure=accepted(m['qualification_manifest'],m['qualification_result'],'residual','temperature-residual-readback.json')
    if (qm['phase']!='qualification' or qm['context_sha256']!=fm['context_sha256']
            or qr['direct_split_bitwise_equal'] is not True
            or any(pins.get(k)!=v for k,v in qclosure.items())):
        raise ValueError('Different accepted prefix qualification')
    seed=root/'full/checkpoint-016384'
    if m['prefix_checkpoint']!=str(seed):raise ValueError('Different imported prefix')
    a=checkpoint(root/'full/checkpoint-008192',m['context_sha256'],COUNTS,8192)
    b=checkpoint(seed,m['context_sha256'],COUNTS,16384)
    pilot=Path(qm['cwd'])/'direct/checkpoint-000128/linear-image-checkpoint.bin'
    if a[:8192].tobytes()!=b[:8192].tobytes() or b[:128].tobytes()!=pilot.read_bytes()[:128*8]:
        raise ValueError('Imported left rows differ from retained/accepted prefix')
    for path in (fullpath,stopfile,*(Path(p) for p in artifacts)):
        item=identity(path)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Conflicting interruption closure')
        pins[item['path']]=item
    return fm,pins
