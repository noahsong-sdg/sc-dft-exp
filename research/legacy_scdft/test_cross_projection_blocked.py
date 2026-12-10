"""Exact unequal-side signed projection, short final tile and corrupted outputs."""
import array
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from block_factor_readback import vector
from cross_projection_blocked_readback import check

R = Path(__file__).resolve().parent


class BlockedProjectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(); cls.base = Path(cls.temp.name); cls.exe = cls.base/'projection.x'
        subprocess.run([shutil.which('gfortran'), '-O2', '-ffp-contract=off', '-fcheck=all', '-ffree-line-length-none',
            '-J', str(cls.base), str(R/'streamed_defect_core.f90'), str(R/'cross_projection_blocked.f90'),
            str(R/'cross_projection_blocked_benchmark.f90'), '-llapack', '-lblas', '-o', str(cls.exe)], check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def test_exact_signed_projection_both_orientations_short_tile_and_corruption(self):
        for left,right in ((33,37),(34,38),(35,39)):
            root = self.base/f'exact-{left}'; root.mkdir(); rank = 3; n = left+right
            c = [[F((7*i+3*k)%17-8, 64) for i in range(n)] for k in range(rank)]
            d = [F(i%4, 4) for i in range(n)]; dk = [F(1 if i%3 else -1, 2) for i in range(n)]
            z = [F((1 << (i%3))-1) for i in range(n)]
            kernels = [root/f'kernel-{i}' for i in (1,2)]
            def kernel(i,j,plane):return F(((13*i+7*j)%23-11) if plane==0 else ((17*i+5*j)%29-14),32)
            for p, first, last in zip(kernels,(0,32),(32,left)):
                with p.open('wb') as stream:array.array('d',(float(kernel(i,j,plane)) for plane in (0,1) for j in range(first,last) for i in range(right))).tofile(stream)
            cp, state = root/'c', root/'state'
            with cp.open('wb') as stream:array.array('d',(float(c[k][i]) for i in range(n) for k in range(rank))).tofile(stream)
            with state.open('wb') as stream:array.array('d',map(float,[F(0)]*(2*n)+dk+z+d)).tofile(stream)
            control='saved-cross-projection-blocked-v1\n'+'\n'.join(map(str,(cp,state,*kernels)))+f'\n{left} {right} 3 {left} 2\n4\n'
            (root/'cross-projection-control.in').write_text(control)
            run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            report=check(root,cp,state,kernels,[left,right],rank,left,4,2,True)
            self.assertEqual(report['independent_coefficients'],rank*n);self.assertFalse(report['complete_H'])
            expected=[]
            for j in range(n):
                for k in range(rank):
                    if j<left:
                        value=sum(c[k][left+i]*d[left+i]*(-kernel(i,j,1)*dk[j]/(1+z[left+i])) for i in range(right))
                    else:
                        value=sum(c[k][i]*d[i]*(-kernel(j-left,i,0)*dk[j]/(1+z[i])) for i in range(left))
                    expected.append(float(value))
            for name in ('reference-projection.bin','blocked-projection.bin'):
                self.assertEqual(vector(root/name,rank*n).tolist(),expected)
            target=root/'blocked-projection.bin'
            with target.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
            with self.assertRaisesRegex(ValueError,'projection mismatch'):check(root,cp,state,kernels,[left,right],rank,left,4,2)
    def test_stale_control_and_wrong_coverage_rejected_before_payload(self):
        for name,control in (('protocol','old-protocol\n'),('coverage','saved-cross-projection-blocked-v1\na\nb\nc\nd\n35 39 3 65 2\n4\n')):
            root=self.base/name;root.mkdir();(root/'cross-projection-control.in').write_text(control)
            run=subprocess.run([str(self.exe)],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(run.returncode,0);self.assertFalse((root/'reference-projection.bin').exists())

    def test_nondyadic_results_match_explicit_ascending_oracle_bitwise(self):
        root=self.base/'order';root.mkdir();source=root/'order.f90'
        source.write_text("""program order
use iso_fortran_env,only:dp=>real64
use cross_projection_blocked,only:new=>accumulate_h
implicit none
integer,parameter::left=35,right=39,n=74,r=5
real(dp)::cd(r,n),w(n),z(n),a(r,n),b(r,n)
real(dp),allocatable::kernel(:,:,:)
integer::i,j,k,l,first,last,nb
w=[(sin(real(i,dp))*.3_dp,i=1,n)];z=[(.1_dp*real(mod(i,7),dp),i=1,n)]
do i=1,n
 do k=1,r
  cd(k,i)=sin(real(7*i+3*k,dp))*.17_dp
 end do
end do
a=0;b=0;nb=1
do first=1,left,32
 last=min(first+31,left);allocate(kernel(right,last-first+1,2))
 do k=1,2
  do j=first,last
   do i=1,right
    kernel(i,j-first+1,k)=sin(real(13*i+7*j+11*k,dp))*.23_dp
   end do
  end do
 end do
 do j=1,right
  do i=1,r
   do l=1,last-first+1
    a(i,left+j)=a(i,left+j)+cd(i,first+l-1)*(-kernel(j,l,1)*w(left+j)/(1+z(first+l-1)))
   end do
  end do
 end do
 do j=first,last
  do i=1,r
   do l=1,right
    a(i,j)=a(i,j)+cd(i,left+l)*(-kernel(l,j-first+1,2)*w(j)/(1+z(left+l)))
   end do
  end do
 end do
 call new(left,first,kernel,w,z,cd,b,nb)
 deallocate(kernel)
end do
if(nb/=left+1.or.any(a/=b))error stop 'Changed ascending summation order'
end program
""")
        exe=root/'order.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
            '-J',str(root),str(R/'cross_projection_blocked.f90'),str(source),
            '-lblas','-o',str(exe)],check=True,capture_output=True)
        result=subprocess.run([str(exe)],cwd=root,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
