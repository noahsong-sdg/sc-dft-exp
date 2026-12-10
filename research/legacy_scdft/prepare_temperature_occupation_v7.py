"""Prepare the seventh streamed2K enrichment, requiring an accepted rank57 full action."""
import array
import json
from pathlib import Path
import resource
import sys
import time

from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from inverse_material_run import check_pins,identity,require
from stream_occupation_enrichment import stream_enrich
from temperature_candidate_readback import occupation,vector
from temperature_residual_readback import checkpoint
from temperature_z_run import expected_beta
from temperature_occupation_parent_v6 import preparation


def copy_block(source,target,count):
    while count:
        chunk=source.read(min(count,1024**2))
        if not chunk:raise ValueError('Truncated enrichment basis')
        target.write(chunk);count-=len(chunk)


def prepare(manifest,result,destination):
    began=time.perf_counter();destination=Path(destination).resolve()
    if destination.exists():raise ValueError('Fresh occupation preparation required')
    am,ar,pins=accepted(manifest,result,'residual','temperature-residual-readback.json')
    cm,cr,cp=accepted(am['candidate_manifest'],am['candidate_result'],'candidate','temperature-candidate-readback.json')
    prep,replayed,mp=preparation(cm['preparation_manifest'],cm['preparation_result'])
    if (ar['temperature_kelvin']!=2 or ar['phase']!='full' or ar['full_native_action_computed'] is not True
            or ar['qualification_left_prefix_preserved'] is not True or ar['full_native_residual_verified'] is not False
            or ar.get('validation_nonrejection',{}).get('candidate_rejected') is not False
            or cr['temperature_kelvin']!=2 or cr['reduced_candidate_verified'] is not True
            or prep['new_rank']!=57 or cm['context_sha256']!=prep['context_sha256']
            or any(pins.get(k)!=v for parent in (cp,mp) for k,v in parent.items())):
        raise ValueError('Unqualified2K occupation action/basis lineage')
    zm=json.loads(Path(am['oracle_manifest']).read_text());geometry=Path(zm['geometry_root'])
    zroot=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    basis=Path(json.loads(Path(cm['preparation_manifest']).read_text())['output_root'])
    if geometry!=Path(prep['geometry_root']):raise ValueError('Different seventh enrichment geometry')
    candidate=Path(cm['cwd']);counts,state=native_arrays(geometry)
    n=2*counts[2];rank=cr['dimensions'][4];beta=expected_beta(2)
    if counts[:4]!=[66867,67940,67940,100] or rank!=57:raise ValueError('Unregistered seventh2K enrichment')
    meta=(basis/'basis.meta').read_text().splitlines()
    if (len(meta)!=5 or meta[0]!='tc-basis-v1' or list(map(int,meta[1].split()))!=[n,rank]
            or float(meta[2])!=beta or meta[3]!=cm['context_sha256']):raise ValueError('Stale enrichment basis')
    paths=(basis/'basis.meta',basis/'basis.bin',zroot/'full-z.bin',candidate/'temperature-candidate.bin')
    require(pins,paths)
    payload=vector(candidate/'temperature-candidate.bin',2*rank+2*n)
    gap=payload[2*rank:2*rank+n]
    phi=array.array('d',(occupation(x,d,beta) for x,d in zip(state['xi'],gap)))
    saved=checkpoint(Path(am['cwd'])/'full/checkpoint-066867',am['context_sha256'],counts,counts[0])
    z=vector(zroot/'full-z.bin',n)
    if any(1+x<=0 for x in z):raise ValueError('Invalid enrichment renormalization')
    image=array.array('d',(-a/(1+b) for a,b in zip(saved,z)))
    direction,action,report=stream_enrich(basis/'basis.bin',n,rank,phi,image)
    for side,count in enumerate(counts[:2]):
        padding=slice(side*counts[2]+count,(side+1)*counts[2])
        if any(direction[padding]) or any(action[padding]):raise ValueError('Nonzero enrichment padding')
    destination.mkdir();meta[1]=f'{n} {rank+1}'
    (destination/'basis.meta').write_text('\n'.join(meta)+'\n')
    with (basis/'basis.bin').open('rb') as incoming,(destination/'basis.bin').open('wb') as outgoing:
        copy_block(incoming,outgoing,8*n*rank);direction.tofile(outgoing)
        copy_block(incoming,outgoing,8*n*rank);action.tofile(outgoing)
        if incoming.read(1):raise ValueError('Unexpected enrichment basis trailer')
    check_pins({'files':list(pins.values())})
    if (destination/'basis.bin').stat().st_size!=16*n*(rank+1):raise ValueError('Incomplete enriched basis')
    for p in (Path(__file__).resolve(),Path(__file__).with_name('stream_occupation_enrichment.py'),
              Path(__file__).with_name('temperature_occupation_parent.py'),
              Path(__file__).with_name('temperature_occupation_parent_v2.py'),
              Path(__file__).with_name('temperature_occupation_parent_v3.py'),
              Path(__file__).with_name('temperature_occupation_parent_v4.py'),
              Path(__file__).with_name('temperature_occupation_parent_v5.py'),
              Path(__file__).with_name('temperature_occupation_parent_v6.py')):
        pins[str(p)]=identity(p)
    report.update(temperature_kelvin=2,beta=beta,context_sha256=cm['context_sha256'],old_rank=rank,new_rank=rank+1,
        action_manifest=str(Path(manifest).resolve()),action_result=str(Path(result).resolve()),
        candidate_manifest=am['candidate_manifest'],candidate_result=am['candidate_result'],
        old_basis_root=str(basis),geometry_root=str(geometry),qe_root=am['qe_root'],
        old_candidate_residual=ar['residual'],full_action_parent_accepted=True,
        new_candidate_solved=False,physical_response_verified=False,guarded_native_seconds=0,
        prior_preparation_manifest=cm['preparation_manifest'],prior_preparation_result=cm['preparation_result'],
        prior_preparation_replayed=True,
        wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        outputs={name:identity(destination/name) for name in ('basis.meta','basis.bin')},files=list(pins.values()))
    (destination/'occupation-preparation.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    return report


if __name__=='__main__':
    if len(sys.argv)!=4:raise SystemExit('usage: prepare_temperature_occupation.py ACTION_MANIFEST RESULT DESTINATION')
    print(json.dumps(prepare(*sys.argv[1:]),indent=2,allow_nan=False))
