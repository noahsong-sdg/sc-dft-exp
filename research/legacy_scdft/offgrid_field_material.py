"""Source-only native selected-field reproduction at four frozen Nb rows."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

from coarse_interpolation_probe import source
from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from fetch_public_response_inputs import digest
from full_map_segment_analysis import binary,seed_context
from inverse_material_run import check_pins,identity,require
from offgrid_row_registration import register
from selected_field_kernel_source import sources
from offgrid_edge_registration import register as register_edge
from offgrid_field_readback import expansion,analyze,periodic_interactions

RESEARCH=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different selected field owner')
    if any((root/n).exists() for n in ('expansion.x','rows.x','registration.json','field-readback.json','rows.txt')):
        raise ValueError('Fresh selected field outputs required')
    pins=check_pins(m)
    parent,pr,parent_closure=accepted(m['field_manifest'],m['field_result'],'field','field-readback.json')
    if any(pins.get(k)!=v for k,v in parent_closure.items()):raise ValueError('Qualified field parent differs')
    if any(m[k]!=parent[k] for k in ('reader_manifest','reader_result','full_root','full_result','geometry_manifest','elph_directory')):
        raise ValueError('Different qualified field source')
    reader,rr,closure=accepted(m['reader_manifest'],m['reader_result'],'reader','reader-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()) or not rr['both_channels_retained']:
        raise ValueError('Selected reader parent differs')
    registration_path=Path(m['registration']);registered=json.loads(registration_path.read_text())
    edge_path=Path(m['edge_registration']);edge=json.loads(edge_path.read_text())
    full=Path(m['full_root']);full_result=Path(m['full_result'])
    required=[registration_path,edge_path,Path(m['moment_directory'])/'cell-moments-raw.bin',full_result,Path(m['kernel_source']),Path(m['gauss_source']),
              Path(m['rotation_source']),Path(m['tetra_source']),Path(m['compiler']),Path(m['c_compiler']),
              RESEARCH/'offgrid_field_rows_driver.f90',RESEARCH/'offgrid_field_expansion.f90',
              RESEARCH/'selected_field_row.f90',RESEARCH/'selected_field_kernel_source.py',
              RESEARCH/'offgrid_field_readback.py',RESEARCH/'portable_gap/streamed_coulomb.f90',
              RESEARCH/'portable_gap/hash_stream.c',Path(__file__).resolve()]
    required.extend(Path(x['path']) for x in [*registered['files'],*edge['files']])
    if m['geometry_manifest']!=reader['geometry_manifest']:
        raise ValueError('Different reader geometry manifest')
    headers=json.loads(Path(m['geometry_manifest']).read_text())['elph_headers']
    expected_headers={str(Path(m['elph_directory'])/'_ph0'/f'pwscf.q_{i}'/f'pwscf.elph{i}') for i in range(1,27)}
    if set(headers)!=expected_headers:raise ValueError('Different numeric elph input paths')
    required.extend(map(Path,headers));require(pins,required)
    register(full,full_result,root/'registration.json')
    if json.loads((root/'registration.json').read_text())!=registered:raise ValueError('Registered field controls differ')
    dims,beta,operator,fields=seed_context(full)
    if dims[:3]!=[66867,67940,67940] or beta!=registered['beta'] or operator!=registered['operator_sha256']:
        raise ValueError('Different native field state')
    _,native=native_arrays(Path((full/'gap-seed.meta').read_text().splitlines()[3]))
    start=dims[2];end=start+dims[1]
    with (root/'partners.bin').open('wb') as f:
        for values in (fields[1],fields[2],fields[0],native['kindx'],native['bindx']):
            f.write(values[start:end].tobytes())
    register_edge(full,Path(m['moment_directory']),Path(m['coefficient_result']),root/'edge-registration.json')
    if json.loads((root/'edge-registration.json').read_text())!=edge:raise ValueError('Different frozen diagnostic edge')
    (root/'rows.in').write_text(repr(beta)+'\n'+repr(edge['xi_ry'])+'\n')
    (root/'points.in').write_text(' '.join(repr(x) for point in edge['points'] for x in point['kv'])+'\n')
    reader_root=Path(reader['cwd'])
    shutil.copyfile(reader_root/'geometry.in',root/'geometry.in')
    (root/'expansion-control.in').write_text(m['elph_directory']+'\n'+str(reader_root/'selected-both-channels.bin')+'\n')
    (root/'geometry.f90').write_text(source(Path(m['rotation_source']).read_bytes(),Path(m['tetra_source']).read_bytes(),''))
    for name,text in sources(Path(m['kernel_source']).read_bytes(),Path(m['gauss_source']).read_bytes()).items():
        (root/name).write_text(text)
    flags=['-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none']
    commands=[[m['c_compiler'],'-O2','-c',str(RESEARCH/'portable_gap/hash_stream.c'),'-o',str(root/'hash.o')],
              [m['compiler'],*flags,str(root/'geometry.f90'),str(RESEARCH/'portable_gap/streamed_coulomb.f90'),
               str(RESEARCH/'offgrid_field_expansion.f90'),str(root/'hash.o'),'-o',str(root/'expansion.x')],
              [m['compiler'],*flags,str(root/'storage.f90'),str(root/'sctk_gauss_legendre.f90'),
               str(root/'sctk_kernel_weight.f90'),str(root/'initialize.f90'),str(RESEARCH/'selected_field_row.f90'),
               str(RESEARCH/'offgrid_field_rows_driver.f90'),'-o',str(root/'rows.x')]]
    (root/'build-commands.json').write_text(json.dumps(commands,indent=2)+'\n')
    def execute(command,log):
        done=subprocess.run(command,cwd=root,capture_output=True,text=True)
        with (root/log).open('a') as f:f.write(done.stdout+done.stderr)
        done.check_returncode();return done.stdout
    for command in commands:execute(command,'build.log')
    console=execute([str(root/'expansion.x')],'expansion.log')
    if console.count('OFFGRID_FIELD_EXPANSION_COMPLETE')!=1:raise ValueError('Incomplete expansion')
    expansions=expansion((root/'expansion.txt').read_text())
    console=execute([str(root/'rows.x')],'rows.log')
    if console.count('OFFGRID_FIELD_ROWS_COMPLETE; fixed coarse partners')!=1:raise ValueError('Incomplete native rows')
    diagnostic=analyze((root/'rows.txt').read_text(),edge)
    periodic_interactions(root/'expanded.bin')
    occupation=binary(root/'occupation.bin',dims[1]);n=2*dims[2]
    checkpoint=binary(full/'full-map-checkpoint-state.bin',8*n)
    error=max(abs(a-b) for a,b in zip(occupation,checkpoint[4*n+start:4*n+end]))
    if error>1e-14:raise ValueError('Frozen native partner occupation differs')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed field manifest')
    names=['edge-registration.json','points.in','registration.json','partners.bin','rows.in','geometry.in','expansion-control.in','geometry.f90',
           'storage.f90','sctk_gauss_legendre.f90','sctk_kernel_weight.f90','initialize.f90','hash.o',
           'build-commands.json','build.log','expansion.x','rows.x','expansion.log','rows.log',
           'expansion.txt','expanded.bin','rows.txt','occupation.bin']
    result=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                expansions=expansions,diagnostic=diagnostic,periodic_interaction_bytes_exact=True,partner_count=dims[1],partner_occupation_max_error=error,
                partner_occupation_bound=1e-14,all_partner_bands_preserved=True,both_channels_retained=True,
                gap_solved=False,offgrid_evaluated=True,conditioned_gap_error_bounded=False,
                physical_response_verified=False,outputs={name:identity(root/name) for name in names})
    (root/'field-readback.json').write_text(json.dumps(result,indent=2)+'\n');return result


if __name__=='__main__':run(Path.cwd())
