"""Extract only Q from a pinned8.05K preparation as cross-temperature trials."""
import json
import math
from pathlib import Path
import struct

from fetch_public_response_inputs import digest
from inverse_material_run import check_pins,identity
from temperature_z_run import expected_beta


def copy_q(source,destination,n,rank):
    source,destination=Path(source),Path(destination);size=8*n*rank
    if n<1 or rank<1 or source.stat().st_size!=2*size:raise ValueError('Stale Q/AQ source size')
    with source.open('rb') as incoming,destination.open('xb') as outgoing:
        remaining=size
        while remaining:
            chunk=incoming.read(min(remaining,256*1024))
            if not chunk:raise ValueError('Truncated source Q')
            outgoing.write(chunk);remaining-=len(chunk)
    return identity(destination)


def source_basis(manifest,result,geometry):
    mp,rp=Path(manifest),Path(result);m=json.loads(mp.read_text());r=json.loads(rp.read_text());root=Path(m['cwd'])
    pins=check_pins(m);receipt=json.loads((root/'results/occupation/receipt.json').read_text())
    if (mp.read_bytes()!=(root/'run-manifest.json').read_bytes() or r.get('terminal_guard_pass') is not True
            or r.get('inputs_unchanged') is not True or r.get('manifest_sha256')!=digest(mp) or r.get('receipt')!=receipt
            or (receipt['status'],receipt['exit'],receipt['error'],receipt['command'],receipt['cwd'])
                !=('PASS',0,None,m['command'],str(root))
            or receipt['guard_source_sha256']!=m['guard_source_sha256'] or receipt['continuous_deadline_s']!=m['guard_seconds']
            or not math.isfinite(receipt['wall_s']) or not 0<receipt['wall_s']<m['guard_seconds']
            or any(not 0<=receipt[k]<=3*1024**3 for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
            or json.loads((root/'campaign_launch_watch.json').read_text())['phase']!='completed'):
        raise ValueError('Unaccepted source trial preparation')
    report=root/'basis/enrichment.json'
    if digest(report)!=r['enrichment_report_sha256']:raise ValueError('Changed source preparation report')
    for path,sha in r['outputs_sha256'].items():
        if digest(Path(path))!=sha:raise ValueError('Changed source basis output')
    basis=root/'basis';meta=(basis/'basis.meta').read_text().splitlines();geometry=Path(geometry)
    old_geometry=Path((Path(m['reduced_directory'])/'reduced-control.in').read_text().splitlines()[1])
    for name in ('native-init.bin','native-init.meta'):
        if digest(geometry/name)!=digest(old_geometry/name):raise ValueError('Cross-temperature trial geometry mismatch')
    if (len(meta)!=5 or meta[0]!='tc-basis-v1' or list(map(int,meta[1].split()))!=[135880,51]
            or struct.pack('=d',float(meta[2]))!=struct.pack('=d',expected_beta(8.05))
            or meta[3]!=m['operator_context_sha256']
            or list(map(int,meta[4].split()))!=[100,10,10,2,66867,67940]
            or (basis/'basis.bin').stat().st_size!=110878080):raise ValueError('Stale source Q metadata')
    for path in (mp,rp,root/'run-manifest.json',root/'results/occupation/receipt.json',root/'campaign_launch_watch.json',
                 report,basis/'basis.meta',basis/'basis.bin',old_geometry/'native-init.bin',old_geometry/'native-init.meta'):
        item=identity(path)
        if item['path'] in pins and pins[item['path']]!=item:raise ValueError('Conflicting source trial pin')
        pins[item['path']]=item
    return basis,meta,pins


def extract_trials(basis,meta,geometry,destination):
    basis,geometry,root=Path(basis),Path(geometry),Path(destination);root.mkdir()
    item=copy_q(basis/'basis.bin',root/'trial-Q.bin',135880,51)
    (root/'trial-Q.meta').write_text('cross-temperature-trial-Q-v1\n66867 67940 67940 51\n'
        +meta[2]+'\n'+meta[3]+'\n'+digest(geometry/'native-init.bin')+'\n'+digest(basis/'basis.bin')+'\n')
    return dict(trial_Q=item,old_operator_images_imported=False,source_beta=float(meta[2]),
                source_operator_context=meta[3],source_basis=identity(basis/'basis.bin'),
                geometry=identity(geometry/'native-init.bin'))
