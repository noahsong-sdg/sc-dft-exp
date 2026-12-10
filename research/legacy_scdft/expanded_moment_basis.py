"""Bind an enlarged basis to accepted complete parents and its saved screen."""
import json
from fractions import Fraction as F
from pathlib import Path

from block_factor_readback import vector
from block_frobenius_enclosure import outward
from compact_tile_material import accepted
from inverse_material_run import identity,require
from projected_gram_enclosure import projected_gram
import inverse_moment_full as base


def replay_bounds(h):
    """Conservative Gershgorin replay of already outward matrix intervals."""
    lower=[];upper=[]
    for i,row in enumerate(h):
        radius=sum((max(abs(F(pair[0])),abs(F(pair[1]))) for j,pair in enumerate(row) if j!=i),F(0))
        lower.append(F(row[i][0])-radius);upper.append(F(row[i][1])+radius)
    return outward(min(lower),False),outward(max(upper),True)


def parents(full_manifest,full_result,screen_manifest,screen_result,screen_validation):
    m,r,pins=accepted(full_manifest,full_result,'moment','inverse-moment-readback.json')
    _,_,_,data=base.context(full_manifest)
    if (r.get('independent_persisted_recheck') is not True or r.get('full_input_coverage') is not True
            or r['independent_persisted_column_checks']!=sum(data['counts'])
            or r['source_ci']!=m['source_ci'] or r['source_commit']!=m['source_commit']
            or m['source_ci']['headSha']!=m['source_commit'] or m['source_ci']['status']!='completed'
            or m['source_ci']['conclusion']!='success'):
        raise ValueError('Accepted complete expanded-basis parent required')
    sm,sr,sv=map(lambda p:json.loads(Path(p).read_text()),(screen_manifest,screen_result,screen_validation))
    if (sr['inputs']!=[identity(Path(p).absolute()) for p in (full_manifest,full_result)]
            or sr['source_ci']!=sm['source_ci'] or sr['source_commit']!=sm['source_ci']['headSha']
            or sr['source_ci']['status']!='completed' or sr['source_ci']['conclusion']!='success'
            or sr.get('original_gram_unchanged') is not True or sr.get('exact_stored_transform_points') is not True
            or sv['result']!=identity(Path(screen_result).absolute())
            or sv.get('independent_rounded_interval_gershgorin_replay') is not True
            or sv.get('all_prefix16_controls_equal') is not True or sv.get('all_classifications_unchanged') is not True):
        raise ValueError('Qualified expanded-basis screen and replay required')
    for item in sm['inputs']:
        if identity(item['path'])!=item:raise ValueError('Changed screen input')
    if any(pins.get(path)!=item for path,item in data['pins'].items()):
        raise ValueError('Incomplete expanded-basis parent closure')
    selection=json.loads(Path(m['selection']).read_text());inputs={x['path']:x for x in selection['inputs']}
    rank=data['rank'];width=min(48,rank);transforms=[];bounds=[]
    if len(sr['blocks'])!=2:raise ValueError('Two screened blocks required')
    for side,block in enumerate(sr['blocks'],1):
        if block['side']!=side:raise ValueError('Changed expanded-basis block order')
        paths=[]
        for suffix in ('singular','vt'):
            paths.extend(Path(p) for p in inputs if Path(p).name==f'block-{side}-factor-{suffix}.bin')
        if len(paths)!=2:raise ValueError('Unique expanded-basis singular/vt pair required')
        require(pins,paths);singular=vector(paths[0],rank);vt=vector(paths[1],rank*rank)
        if min(singular)<=0 or any(b>a for a,b in zip(singular,singular[1:])):
            raise ValueError('Invalid expanded-basis singular ordering')
        s=[[vt[i*rank+j]/singular[j] for j in range(width)] for i in range(rank)]
        if [row[:min(16,rank)] for row in s]!=data['transforms'][side-1]:
            raise ValueError('Different accepted basis prefix')
        bounded=projected_gram(data['blocks'][side-1]['gram'],s)
        chosen=[c for c in block['candidates'] if c['width']==width]
        if (len(chosen)!=1 or chosen[0]['transform_rows']!=s
                or any(chosen[0][key]!=value for key,value in bounded.items())):
            raise ValueError('Changed independently reconstructed expanded Gram')
        a,b=replay_bounds(bounded['gram_intervals'])
        replay=[row for row in sv['rows'] if row['side']==side and row['width']==width]
        if (len(replay)!=1 or replay[0]['replayed_lower']!=a or replay[0]['replayed_upper']!=b
                or a<=0 or replay[0]['positive_lower'] is not True):
            raise ValueError('Positive independently replayed expanded Gram required')
        transforms.append(s);bounds.append((a,b))
    for path in map(lambda p:Path(p).absolute(),(screen_manifest,screen_result,screen_validation)):
        pins[str(path)]=identity(path)
    data.update(transforms=transforms,basis_gram_lower=min(a for a,b in bounds),
                basis_gram_upper=max(b for a,b in bounds),expanded_block_width=width,pins=pins)
    return data
