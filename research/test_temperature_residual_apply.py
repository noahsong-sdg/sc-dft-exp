"""Rank1 native apply on nonsymmetric dense fixtures and persisted checkpoints."""
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent


class ResidualApplyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'stubs.f90').write_text('''module kinds
 use iso_fortran_env,only:dp=>real64
end module
module sctk_val
 use kinds
 integer::ngap(2),ngapmax,fault=0
 integer,allocatable::kindx(:,:)
 real(dp)::beta=78943.75620101669_dp
end module
module slab_operator
contains
 subroutine clear_slab()
 end subroutine
 subroutine ensure_slab(i,j)
 integer,intent(in)::i,j
 end subroutine
end module
module tc_native_oracle
 use kinds
contains
 subroutine native_pair(i,j,pair)
 integer,intent(in)::i,j
 real(dp),intent(out)::pair(2)
 pair=[.1_dp*i+.03_dp*j,-.02_dp*i+.05_dp*j]
 end subroutine
end module
module tiled_operator
 use kinds
 use tc_native_oracle
 use sctk_val,only:ngap,fault
contains
 subroutine build_tile(first,last,tile,width)
 integer,intent(in)::first,last,width
 real(dp),intent(out)::tile(ngap(2),first:last,2)
 integer::i,j
 do i=first,last
 do j=1,ngap(2)
 call native_pair(i,j,tile(j,i,:))
 end do
 end do
 if(fault==1)tile(:,:,2)=tile(:,:,1)
 end subroutine
end module
''')
        (cls.root/'caller.f90').write_text('''program test
 use kinds
 use sctk_val
 use temperature_residual_apply
 implicit none
 integer::unit,first,last,g,i
 real(dp),allocatable::chi(:,:)
 character(1024)::previous
 open(newunit=unit,file='input.in',status='old')
 read(unit,*)ngap,first,last,fault
 read(unit,'(a)')previous
 close(unit)
 ngapmax=maxval(ngap)
 allocate(kindx(ngapmax,2),chi(ngapmax,2));chi=0
 do g=1,2
 do i=1,ngap(g)
 kindx(i,g)=i
 chi(i,g)=(-1._dp)**(g+1)*.001_dp*g*i
 end do
 end do
 call apply_rows('out',repeat('a',64),first,last,trim(previous),chi)
end program
''')
        cls.exe=cls.root/'action.x'
        subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-ffree-line-length-none','-fcheck=all',
                        str(cls.root/'stubs.f90'),str(R/'portable_gap/linear_image_checkpoint.f90'),
                        str(R/'temperature_residual_apply.f90'),str(cls.root/'caller.f90'),'-lblas','-o',str(cls.exe)],
                       cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def setUp(self):
        self.temp_case=tempfile.TemporaryDirectory(dir=self.root);self.addCleanup(self.temp_case.cleanup)
        self.case=Path(self.temp_case.name);self.number=0

    def execute(self,counts,first,last,previous='-',fault=0):
        self.number+=1;root=self.case/str(self.number);root.mkdir();(root/'out').mkdir()
        for done in range(first,last+1):
            if done%8192==0 or done==last:(root/'out'/f'checkpoint-{done:06d}').mkdir()
        (root/'input.in').write_text(f'{counts[0]} {counts[1]} {first} {last} {fault}\n{previous}\n')
        done=subprocess.run([self.exe],cwd=root,capture_output=True,text=True)
        return done,root/'out'

    def payload(self,root,last):return (root/f'checkpoint-{last:06d}'/'linear-image-checkpoint.bin').read_bytes()

    def assert_dense(self,root,counts,last):
        n=max(counts);values=struct.unpack(f'<{2*n}d',self.payload(root,last))
        for i in range(1,n+1):
            expected=sum((.1*i+.03*j)*(-.002*j) for j in range(1,counts[1]+1)) if i<=last else 0
            self.assertAlmostEqual(values[i-1],expected,delta=2e-12*max(1,abs(expected)))
            expected=sum((-.02*k+.05*i)*(.001*k) for k in range(1,last+1)) if i<=counts[1] else 0
            self.assertAlmostEqual(values[n+i-1],expected,delta=2e-12*max(1,abs(expected)))

    def test_direct_split_bitwise_and_short_final_tile_dense(self):
        counts=(131,137)
        done,direct=self.execute(counts,1,128);self.assertEqual(done.returncode,0,done.stderr)
        done,head=self.execute(counts,1,64);self.assertEqual(done.returncode,0,done.stderr)
        done,tail=self.execute(counts,65,128,head/'checkpoint-000064');self.assertEqual(done.returncode,0,done.stderr)
        self.assertEqual(self.payload(direct,128),self.payload(tail,128));self.assert_dense(tail,counts,128)
        done,full=self.execute(counts,129,131,tail/'checkpoint-000128');self.assertEqual(done.returncode,0,done.stderr)
        self.assert_dense(full,counts,131)

    def test_internal_checkpoint_partial_and_final(self):
        done,root=self.execute((8259,5),1,8259);self.assertEqual(done.returncode,0,done.stderr)
        self.assert_dense(root,(8259,5),8192);self.assert_dense(root,(8259,5),8259)

    def test_wrong_orientation_fails_uncached_controls(self):
        done,_=self.execute((67,71),1,67,fault=1)
        self.assertNotEqual(done.returncode,0);self.assertIn('Uncached nonlinear map mismatch',done.stderr)

    def test_stale_and_corrupt_predecessor_reject(self):
        done,head=self.execute((131,137),1,64);self.assertEqual(done.returncode,0,done.stderr)
        checkpoint=head/'checkpoint-000064';meta=checkpoint/'linear-image-checkpoint.meta';original=meta.read_text()
        lines=original.splitlines();oldtemp=lines.copy();oldtemp[3]='1.0'
        for text in (original.replace('a'*64,'b'*64),'\n'.join(oldtemp)+'\n',original+'extra\n'):
            meta.write_text(text);done,_=self.execute((131,137),65,128,checkpoint);self.assertNotEqual(done.returncode,0)
        meta.write_text(original);binary=checkpoint/'linear-image-checkpoint.bin';raw=binary.read_bytes()
        for payload in (raw[:-8],struct.pack('<d',float('nan'))+raw[8:]):
            binary.write_bytes(payload);done,_=self.execute((131,137),65,128,checkpoint);self.assertNotEqual(done.returncode,0)

    def test_invalid_range_and_predecessor_reject(self):
        for first,last,previous in ((0,64,'-'),(1,63,'-'),(64,128,'anything'),(1,64,'anything'),(65,128,'-')):
            done,_=self.execute((131,137),first,last,previous);self.assertNotEqual(done.returncode,0)


if __name__=='__main__':unittest.main()
