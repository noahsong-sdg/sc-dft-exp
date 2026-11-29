"""Exact cross-grid interaction indices; no interaction values or gap solve."""
import array
import hashlib
import re

SHA256 = '3ea76c7d08028cd65a57195edecbddd5573b4d1e6d93a7e61eceb9815041dfb5'
STORAGE = '''module kinds
 use iso_fortran_env, only: dp=>real64
end module
module symm_base
 integer :: nsym
 integer,allocatable :: s(:,:,:)
 logical :: time_reversal
end module
module cell_base
 use kinds
 real(dp) :: at(3,3)
end module
module disp
 use kinds
 integer :: nq1,nq2,nq3,nqs
 real(dp),allocatable :: x_q(:,:)
end module
module sctk_val
 integer :: nqbz
end module
'''
DRIVER = '''program shifted_geometry
 use kinds
 use symm_base
 use cell_base
 use disp
 use sctk_val
 use native_geometry
 implicit none
 integer :: u,i,ios
 integer,allocatable :: counts(:,:),indices(:,:,:,:)
 character(80) :: tag,extra
 open(newunit=u,file='geometry.in',status='old')
 read(u,'(a)') tag
 if(trim(tag)/='shifted-kernel-geometry-v1') error stop 'schema'
 read(u,*) nq1,nqs,nsym,time_reversal
 if(nq1<2.or.nq1>16.or.nqs<1.or.nqs>512.or.nsym<1.or.nsym>48) error stop 'dimensions'
 nq2=nq1;nq3=nq1;nqbz=nq1**3
 allocate(s(3,3,nsym),x_q(3,nqs),counts(nqs,nqbz),indices(2,nsym*2,nqs,nqbz))
 read(u,*) at
 read(u,*) s
 read(u,*) x_q
 read(u,*,iostat=ios) extra
 if(ios>=0) error stop 'trailing control'
 close(u)
 call k_kplusq_sym(1,nqbz,counts,indices)
 open(newunit=u,file='geometry.bin',access='stream',form='unformatted',status='new')
 write(u) counts,indices
 close(u)
 print '(a)', 'SHIFTED_KERNEL_GEOMETRY_COMPLETE; no interaction values or gap solve'
end program
'''


def source(data):
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError('Pinned native rotation source differs')
    text = data.decode()
    routines = re.findall(r'(?ims)^SUBROUTINE k_kplusq_sym\(.*?^END SUBROUTINE k_kplusq_sym\s*$', text)
    if len(routines) != 1:
        raise ValueError('Unique native geometry routine required')
    return text.split('MODULE sctk_rotate_kernel')[0]+STORAGE+'module native_geometry\ncontains\n'+routines[0]+'\nend module\n'+DRIVER


def reference(n, rotations, transfers, time_reversal):
    """Integers are doubled cell coordinates: left even, right odd."""
    if (not isinstance(n, int) or not 2 <= n <= 16 or not rotations or len(rotations) > 48
            or not transfers or len(transfers) > 512 or type(time_reversal) is not bool):
        raise ValueError('Bounded declared geometry required')
    if any(len(q) != 3 or any(type(x) is not int or x % 2 != 1 for x in q) for q in transfers):
        raise ValueError('Transfers must connect even to odd cell coordinates')
    if any(len(s) != 3 or any(len(row) != 3 or any(type(x) is not int for x in row) for row in s) for s in rotations):
        raise ValueError('Integer crystal rotations required')
    cells=n**3; nq=len(transfers); slots=2*len(rotations)
    counts=array.array('i',[0])*(nq*cells)
    indices=array.array('i',[0])*(2*slots*nq*cells)
    coverage=array.array('i',[0])*(cells*cells)
    for iq,q in enumerate(transfers):
        for k in range(cells):
            p=(2*(k//n**2),2*(k//n % n),2*(k % n))
            for s in rotations:
                left=[sum(a*b for a,b in zip(row,p)) for row in s]
                right=[sum(a*(b+c) for a,b,c in zip(row,p,q)) for row in s]
                for sign in ((1,-1) if time_reversal else (1,)):
                    a=[sign*x for x in left]; b=[sign*x-1 for x in right]
                    if any(x % 2 for x in (*a,*b)):
                        continue
                    i,j,l=(x//2 % n for x in a); target=l+n*j+n*n*i
                    i,j,l=(x//2 % n for x in b); partner=l+n*j+n*n*i
                    c=iq+nq*target; slot=counts[c]
                    offset=2*(slot+slots*c)
                    indices[offset:offset+2]=array.array('i',[partner+1,k+1])
                    counts[c]+=1; coverage[partner+cells*target]+=1
    return counts,indices,coverage


def compare(path, n, rotations, transfers, time_reversal):
    counts,indices,coverage=reference(n,rotations,transfers,time_reversal)
    native=array.array('i');native.frombytes(path.read_bytes())
    if native.itemsize != 4 or len(native) != len(counts)+len(indices):
        raise ValueError('Native geometry payload shape differs')
    if native[:len(counts)] != counts or native[len(counts):] != indices:
        raise ValueError('Native and exact cross-grid geometry differ')
    return dict(native_indices_exact=True,assignments=sum(counts),pairs=len(coverage),
                uncovered_pairs=coverage.count(0),multiplicity_min=min(coverage),
                multiplicity_max=max(coverage),time_reversal=time_reversal)
