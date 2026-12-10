"""Independent saved-array checks for two nonlinear2K warm starts, not full SCDFT."""
import array
import math
from pathlib import Path
import struct

from compare_legacy_gap import native_arrays
from temperature_z_run import expected_beta

HEADER='temperature-2K-nonlinear-candidate-v1; FULL native residual required'
AMPLITUDES=(1.,2.)
RYTOEV=13.605693122994017


def occupation(x,gap,beta):
    energy=math.hypot(x,gap)
    if energy==0:return 0.
    denominator=beta/2 if x==0 else math.tanh(beta*abs(x)/2)/abs(x)
    return gap/energy*math.tanh(beta*energy/2)/denominator


def vector(path,count):
    path=Path(path)
    if path.stat().st_size!=8*count:raise ValueError('Candidate binary size')
    values=array.array('d')
    with path.open('rb') as incoming:values.fromfile(incoming,count)
    if not all(map(math.isfinite,values)):raise ValueError('Nonfinite candidate payload')
    return values


def readback(root,basis,geometry,oldgap,context):
    root,basis,geometry=map(Path,(root,basis,geometry))
    counts,state=native_arrays(geometry);left,right,maximum,nx=counts[:4];n=2*maximum
    meta=(geometry/'native-init.meta').read_text().splitlines()
    if len(meta)!=4 or meta[3].strip()!='T':raise ValueError('Candidate initialization convention')
    emin=float(meta[2].split()[1])
    if not math.isfinite(emin) or emin<=0:raise ValueError('Candidate Fermi window')
    x,dk=state['xi'],state['dk']
    fermi=[[side*maximum+i for i in range(count) if abs(x[side*maximum+i])<emin]
           for side,count in enumerate((left,right))]
    support=[[i for i in indices if dk[i]>0] for indices in fermi]
    denominators=[math.fsum(dk[i] for i in indices) for indices in fermi]
    if any(not indices for indices in support) or min(denominators)<=0:raise ValueError('Candidate Fermi support')
    def fermi_values(values):
        means=[math.fsum(dk[i]*values[i] for i in indices)/denom for indices,denom in zip(fermi,denominators)]
        return means,min(values[i] for indices in support for i in indices)
    lines=(root/'temperature-candidate.meta').read_text().splitlines()
    if len(lines)!=7 or lines[0]!=HEADER:raise ValueError('Candidate result schema')
    dimensions=list(map(int,lines[1].split()));rank=dimensions[4] if len(dimensions)==6 else 0
    if dimensions!=[left,right,maximum,nx,rank,2] or not 1<=rank<=64:raise ValueError('Candidate dimensions')
    scalars=list(map(float,lines[2].split()))
    if (scalars!=[expected_beta(2),expected_beta(8.05),RYTOEV,emin] or lines[3]!=context):
        raise ValueError('Stale candidate temperatures/context')
    beta=scalars[0]
    bm=(basis/'basis.meta').read_text().splitlines()
    if (len(bm)!=5 or bm[0]!='tc-basis-v1' or list(map(int,bm[1].split()))!=[n,rank]
            or float(bm[2])!=beta or bm[3]!=context
            or list(map(int,bm[4].split()))!=[nx,10,10,2,left,right]
            or (basis/'basis.bin').stat().st_size!=16*n*rank):raise ValueError('Stale nonlinear operator basis')
    reported=[list(map(float,line.split())) for line in lines[4:6]]
    for amplitude,row in zip(AMPLITUDES,reported):
        if (len(row)!=6 or not all(map(math.isfinite,row)) or row[0]!=amplitude or row[1]!=int(row[1])
                or not 1<=row[1]<=40 or not 0<=row[2]<=1e-13 or min(row[3:5])<=.001 or row[5]<=0):
            raise ValueError('Invalid nonlinear candidate branch/residual')
    spread_reported,orth=map(float,lines[6].split())
    if not 0<=spread_reported<=1e-8 or not 0<=orth<=1e-10:raise ValueError('Candidate spread/orthogonality')
    data=vector(root/'temperature-candidate.bin',2*rank+2*n)
    coeff=[data[j*rank:(j+1)*rank] for j in range(2)]
    gaps=[data[2*rank+j*n:2*rank+(j+1)*n] for j in range(2)]
    starts=vector(root/'start-coefficients.bin',2*rank)
    seed=vector(oldgap,n);oldmeans,_=fermi_values(seed)
    if oldmeans[0]*oldmeans[1]<=0:raise ValueError('Invalid old-gap orientation')
    orientation=math.copysign(1.,oldmeans[0]);seed=array.array('d',(orientation*v for v in seed))
    oldmeans,oldminimum=fermi_values(seed)
    if oldminimum<=0:raise ValueError('Old gap not definite on Fermi support')
    oldmean=math.fsum(oldmeans)/2
    for side,count in enumerate((left,right)):
        padding=slice(side*maximum+count,(side+1)*maximum)
        if any(v!=0 for values in (*gaps,seed,x,dk) for v in values[padding]):raise ValueError('Nonzero candidate padding')
    phi=[array.array('d',(occupation(a,b,beta) for a,b in zip(x,gap))) for gap in gaps]
    initial=[array.array('d',(occupation(a,b*amplitude/(1000*RYTOEV*oldmean),beta) for a,b in zip(x,seed)))
             for amplitude in AMPLITUDES]
    reconstructed=[array.array('d',[0.])*n for _ in range(2)]
    coefficient_residual=[0.,0.];start_error=[0.,0.]
    with (basis/'basis.bin').open('rb') as incoming:
        for column in range(rank):
            q=array.array('d');q.fromfile(incoming,n)
            if not all(map(math.isfinite,q)):raise ValueError('Nonfinite candidate Q')
            for j in range(2):
                projected=math.fsum(a*b for a,b in zip(q,phi[j]))
                coefficient_residual[j]=max(coefficient_residual[j],abs(projected-coeff[j][column]))
                initial_projected=math.fsum(a*b for a,b in zip(q,initial[j]))
                start_error[j]=max(start_error[j],abs(initial_projected-starts[j*rank+column]))
        for column in range(rank):
            u=array.array('d');u.fromfile(incoming,n)
            if not all(map(math.isfinite,u)):raise ValueError('Nonfinite candidate U')
            for j in range(2):
                for i,value in enumerate(u):reconstructed[j][i]+=value*coeff[j][column]
    reconstruction_error=[max(abs(a-b) for a,b in zip(values,gap)) for values,gap in zip(reconstructed,gaps)]
    if max(reconstruction_error+start_error)>2e-13:raise ValueError('Candidate action or2K starting projection mismatch')
    if max(coefficient_residual)>1e-13:raise ValueError('Independent nonlinear coefficient residual fails')
    results=[]
    for j,gap in enumerate(gaps):
        means,minimum=fermi_values(gap);means=[v*1000*RYTOEV for v in means];minimum*=1000*RYTOEV
        if min(means)<=.001 or minimum<=0:raise ValueError('Independent nonzero conventional branch fails')
        if (abs(coefficient_residual[j]-reported[j][2])>2e-15
                or max(abs(a-b) for a,b in zip(means+[minimum],reported[j][3:]))>1e-10):
            raise ValueError('Candidate reported residual/Fermi metrics disagree')
        results.append(dict(initial_amplitude_mev=AMPLITUDES[j],iterations=int(reported[j][1]),
                            coefficient_residual=coefficient_residual[j],fermi_averages_mev=means,
                            min_positive_weight_fermi_gap_mev=minimum,start_projection_error=start_error[j],
                            Uc_reconstruction_error=reconstruction_error[j]))
    scale=max(abs(v) for gap in gaps for v in gap)
    spread=max(abs(a-b) for a,b in zip(*gaps))/scale
    if spread>1e-8 or abs(spread-spread_reported)>1e-12:raise ValueError('Independent warm-start agreement fails')
    if (root/'native.log').read_text().count('TEMPERATURE_2K_NONLINEAR_CANDIDATE_PASS')!=1:
        raise ValueError('Missing nonlinear candidate marker')
    return dict(temperature_kelvin=2,beta=beta,context_sha256=context,dimensions=dimensions,cases=results,
                cross_start_relative_gap_difference=spread,reduced_candidate_verified=True,
                old_gap_is_initial_iterate_only=True,old_mode_certificate_imported=False,
                full_native_residual_verified=False,full_space_conditioning_verified=False,physical_response_verified=False)
