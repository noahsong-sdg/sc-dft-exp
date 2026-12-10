"""Independent complete-image normalization and selected2K Ritz readback."""
import array
import math
from pathlib import Path
import struct

from saved_mode_audit import audit
from compare_legacy_gap import native_arrays
from temperature_image_run import checkpoint_metadata
from temperature_z_run import expected_beta

N=135880
RANK=51


def readback(root,checkpoint,trials,zroot,geometry,context):
    root,checkpoint,trials,zroot,geometry=map(Path,(root,checkpoint,trials,zroot,geometry))
    checkpoint_metadata(checkpoint,context,66867)
    meta=(root/'basis.meta').read_text().splitlines()
    if (len(meta)!=5 or meta[0]!='tc-basis-v1' or list(map(int,meta[1].split()))!=[N,RANK]
            or struct.pack('=d',float(meta[2]))!=struct.pack('=d',expected_beta(2)) or meta[3]!=context
            or list(map(int,meta[4].split()))!=[100,10,10,2,66867,67940]
            or (root/'basis.bin').stat().st_size!=16*N*RANK):raise ValueError('Stale2K Ritz basis')
    selected=(root/'selected.meta').read_text().splitlines()
    if not selected:raise ValueError('Missing selected mode')
    index,columns=map(int,selected[0].split())
    if columns!=RANK or not 0<=index<=RANK or len(selected)!=(2 if index else 1):raise ValueError('Invalid2K selected index')
    lines=(root/'ritz.meta').read_text().splitlines()
    if len(lines)!=RANK+1 or lines[0]!='tc-ritz-v1; index real imag normalized-residual channel avg1 avg2 margin':
        raise ValueError('Incomplete Ritz spectrum')
    modes=[]
    for j,line in enumerate(lines[1:],1):
        fields=list(map(float,line.split()))
        if (len(fields) not in (3,8) or not all(map(math.isfinite,fields)) or fields[0]!=j
                or ((fields[2]==0)!=(len(fields)==8))):raise ValueError('Invalid Ritz mode')
        if len(fields)==8:
            if fields[3]<0 or fields[4] not in (-1,0,1) or fields[7]<0:raise ValueError('Invalid Ritz diagnostics')
            modes.append(fields)
    candidates=[f for f in modes if f[1]>0 and f[4]==1]
    best=max(candidates,key=lambda f:f[1]) if candidates else None
    if index!=(0 if best is None else int(best[0])):raise ValueError('Different selected conventional Ritz candidate')
    coefficients=None
    if index:
        eigenvalue,reported=map(float,selected[1].split())
        if [eigenvalue,reported]!=best[1:2]+best[3:4]:raise ValueError('Different selected Ritz diagnostics')
        raw=(root/'selected-coefficients.bin').read_bytes()
        if len(raw)!=8*RANK:raise ValueError('Selected coefficient size')
        coefficients=struct.unpack('<51d',raw)
        if not all(map(math.isfinite,coefficients)):raise ValueError('Nonfinite selected coefficients')
    elif any((root/n).exists() for n in ('selected.bin','selected-coefficients.bin')):
        raise ValueError('Unexpected absent-mode payload')
    zmeta=(zroot/'full-z.meta').read_text().splitlines()
    if (len(zmeta)!=4 or zmeta[0]!='native-Z-v1; binary64 Fortran order'
            or list(map(int,zmeta[1].split()))!=[66867,67940,67940,100,1] or zmeta[3].strip()!='F'
            or struct.pack('=d',float(zmeta[2].split()[0]))!=struct.pack('=d',expected_beta(2))):
        raise ValueError('Stale2K mode Z metadata')
    z=array.array('d')
    with (zroot/'full-z.bin').open('rb') as incoming:z.fromfile(incoming,N)
    if (zroot/'full-z.bin').stat().st_size!=8*N or not all(math.isfinite(x) and 1+x>0 for x in z):raise ValueError('Invalid mode normalization Z')
    vector=array.array('d',[0.])*N;image=array.array('d',[0.])*N
    with (root/'basis.bin').open('rb') as basis,(trials/'trial-Q.bin').open('rb') as original:
        for j in range(RANK):
            payload=basis.read(8*N)
            if len(payload)!=8*N or payload!=original.read(8*N):raise ValueError('Changed Q-only Ritz vectors')
            if coefficients is not None:
                q=array.array('d');q.frombytes(payload)
                for i,value in enumerate(q):vector[i]+=coefficients[j]*value
        if original.read(1):raise ValueError('Trial Q trailer')
        with (checkpoint/'linear-image-checkpoint.bin').open('rb') as incoming:
            for j in range(RANK):
                source=array.array('d');source.fromfile(incoming,N)
                normalized=array.array('d');normalized.fromfile(basis,N)
                for i,(value,saved) in enumerate(zip(source,normalized)):
                    expected=-value/(1+z[i])
                    if not math.isfinite(saved) or not math.isfinite(expected) or struct.pack('=d',saved)!=struct.pack('=d',expected):
                        raise ValueError('Ritz images not exactly once normalized from complete2K sums')
                    if coefficients is not None:image[i]+=coefficients[j]*saved
    checked=None;relative=None;qualified=False
    if index:
        checked=audit(root,geometry)
        values=array.array('d')
        with (root/'selected.bin').open('rb') as incoming:values.fromfile(incoming,2*N)
        residual=array.array('d',(a-eigenvalue*v for a,v in zip(image,vector)))
        discrepancy=max(max(abs(a-b) for a,b in zip(vector,values[:N])),max(abs(a-b) for a,b in zip(residual,values[N:])))
        if discrepancy>2e-13:raise ValueError('Saved mode differs from independent full-image recombination')
        norm=math.sqrt(math.fsum(v*v for v in vector));inorm=math.sqrt(math.fsum(v*v for v in image))
        if norm==0:raise ValueError('Zero fresh mode')
        relative=math.sqrt(math.fsum(v*v for v in residual))/max(inorm,abs(eigenvalue)*norm)
        if abs(relative-reported)>5e-12:raise ValueError('Independent selected full-image residual mismatch')
        counts,state=native_arrays(geometry)
        if counts[:3]!=[66867,67940,67940]:raise ValueError('Different mode geometry')
        emin=float((geometry/'native-init.meta').read_text().splitlines()[2].split()[1])
        margin=max(1e-10*max(map(abs,vector)),100*max(map(abs,residual)))
        orientation=math.copysign(1.,checked['sides'][0]['fermi_average'])
        supported=[i+side*67940 for side,count in enumerate(counts[:2]) for i in range(count)
                   if state['dk'][i+side*67940]>0 and abs(state['xi'][i+side*67940])<emin]
        if (not checked['same_sign_fermi_averages'] or not supported
                or min(orientation*vector[i] for i in supported)<=margin):
            raise ValueError('Independent conventional channel is not definite')
        # Keep the historical eigenmode seed requirements; no post-failure relaxation.
        qualified=eigenvalue>1 and reported<=1e-9 and relative<=1e-9 and checked['same_sign_fermi_averages']
    console=(root/'native.log').read_text()
    if console.count('TEMPERATURE_2K_FRESH_RITZ_COMPUTATION_PASS')!=1:raise ValueError('Missing fresh Ritz computation marker')
    return dict(temperature_kelvin=2,beta=expected_beta(2),context_sha256=context,basis_columns=RANK,
                selected_index=index,selected_eigenvalue=None if best is None else best[1],
                selected_reported_residual=None if best is None else best[3],independent_selected_residual=relative,
                selected_saved_audit=checked,all_Q_bytes_unchanged=True,all_images_once_normalized_bitwise=True,
                gap_seed_qualified=qualified,fresh_Ritz_computation_verified=True,full_basis_built=True,
                independent_all_mode_residuals_checked=False,
                full_gap_solved=False,physical_response_verified=False)
