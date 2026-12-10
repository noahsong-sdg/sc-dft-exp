"""Receipt-only historical stage costs; not a new numerical qualification."""
import argparse
import json
import math
from pathlib import Path

from inverse_material_run import identity

GROUPS=('portable-z-sweep-*','portable-basis-production-*',
        'portable-basis-enrichment-*','portable-full-map-segment-*')


def audit(research):
    research=Path(research).resolve();groups=[];inputs={};seen=set()
    for pattern in GROUPS:
        rows=[];without=[]
        for root in sorted((research/'raw').glob(pattern)):
            receipts=sorted(root.glob('results/*/receipt.json'))
            if not receipts:without.append(str(root));continue
            mp=root/'run-manifest.json';manifest=json.loads(mp.read_text());inputs[str(mp)]=identity(mp)
            for path in receipts:
                if path in seen:raise ValueError('Double-counted receipt')
                seen.add(path);r=json.loads(path.read_text());inputs[str(path)]=identity(path)
                if r['cwd']!=str(root) or r['command']!=manifest['command']:
                    raise ValueError('Receipt owner differs from manifest')
                wall=r['wall_s'];peak=r['max_individual_descendant_rss_bytes']
                if not math.isfinite(wall) or wall<0 or peak<0 or r['status'] not in ('PASS','FAIL'):
                    raise ValueError('Invalid receipt cost')
                rows.append(dict(root=root.name,status=r['status'],wall_s=wall,individual_peak_bytes=peak,
                                 rows=manifest.get('rows'),completed_rows=manifest.get('completed_rows'),
                                 last_row=manifest.get('last_row'),candidate_sha256=manifest.get('candidate_sha256'),
                                 old_columns=manifest.get('old_columns'),error=r.get('error')))
        groups.append(dict(pattern=pattern,receipt_count=len(rows),roots_without_receipt=without,
                           charged_s=math.fsum(r['wall_s'] for r in rows),
                           pass_s=math.fsum(r['wall_s'] for r in rows if r['status']=='PASS'),
                           fail_s=math.fsum(r['wall_s'] for r in rows if r['status']=='FAIL'),
                           records=rows))
    for path,item in inputs.items():
        if identity(Path(path))!=item:raise ValueError('Changed historical cost input')
    return dict(scope='Historical receipt stage subsets; not cumulative campaign total or end-to-end response cost',
                scientific_source_closures_requalified=False,groups=groups,inputs=list(inputs.values()))


def render(result):
    # One record per line keeps the machine-readable evidence reviewable.
    groups=result['groups'];head={k:v for k,v in result.items() if k not in ('groups','inputs')}
    text=json.dumps(head,indent=2)[:-2]+',\n "groups": [\n'
    rendered=[]
    for group in groups:
        records=group['records'];g={k:v for k,v in group.items() if k!='records'}
        rendered.append(json.dumps(g)[:-1]+',"records":[\n'+',\n'.join(json.dumps(r) for r in records)+'\n]}')
    text+=',\n'.join(rendered)+'\n],"inputs":[\n'
    text+=',\n'.join(json.dumps(i) for i in result['inputs'])+'\n]}\n'
    return text


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('research',type=Path);p.add_argument('output',type=Path)
    args=p.parse_args()
    with args.output.open('x') as f:f.write(render(audit(args.research)))
