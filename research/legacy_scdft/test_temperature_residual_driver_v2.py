"""Actual frozen/corrected driver lifecycle with dxq allocated only by the grid."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent


class ResidualDriverLifecycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'stubs.f90').write_text('''module kinds
 use iso_fortran_env,only:dp=>real64
end module
module constants
 use kinds
 real(dp),parameter::K_BOLTZMANN_RY=1.380649e-23_dp/(4.3597447222071e-18_dp/2)
end module
module sctk_val
 use kinds
 integer::ngap(2)=[66867,67940],ngapmax=67940,nx=100,nmf=10,ne=50
 real(dp)::beta=1,emin=1.e-7_dp,xic=-1
 logical::zero_kelvin=.true.
 character(100)::initial_delta='constant'
 real(dp),allocatable::Z(:,:),xi(:,:),dk(:,:),delta(:,:),dxq(:,:)
end module
module environment
contains
 subroutine environment_start(name)
 character(*),intent(in)::name
 end subroutine
 subroutine environment_end(name)
 character(*),intent(in)::name
 print *,'LIFECYCLE_COMPLETE'
 end subroutine
end module
module mp_world
 integer::nproc=1
end module
module input_parameters
 character(80)::calculation='scdft',restart_mode='from_scratch'
end module
module elph_tetra_mod
 logical::lshift_q=.false.
end module
module sctk_stdin
contains
 subroutine stdin_control()
 end subroutine
 subroutine stdin_scdft()
 use sctk_val
 if(allocated(dxq))error stop 'Fixture must begin with unallocated dxq'
 print *,'DXQ_UNALLOCATED_AT_STDIN'
 end subroutine
end module
module sctk_read_file
contains
 subroutine degenerated_band()
 end subroutine
 subroutine read_a2Fsave()
 end subroutine
 subroutine read_elph()
 end subroutine
end module
module saved_coulomb
contains
 subroutine read_saved_coulomb()
 end subroutine
 subroutine check_saved_coefficients()
 end subroutine
end module
module sctk_ini_delta
contains
 subroutine energy_grid()
 use sctk_val
 allocate(dxq(ngapmax,2),Z(ngapmax,2),xi(ngapmax,2),dk(ngapmax,2),delta(ngapmax,2))
 dxq=0;Z=0;xi=0;dk=1;delta=1.e-4_dp
 end subroutine
 subroutine ini_delta(need)
 use sctk_val
 logical,intent(in)::need
 integer::unit,mode
 open(newunit=unit,file='mode.in',status='old')
 read(unit,*)mode
 close(unit)
 if(mode==1)dxq(1,1)=.1_dp
 print *,'INIT_STATE_READY'
 end subroutine
end module
module native_state_io
contains
 subroutine verify_initialized_state(root)
 use sctk_val
 character(*),intent(in)::root
 if(.not.allocated(dxq))error stop 'Missing initialized state'
 end subroutine
 subroutine read_full_Z(root,index,full)
 use kinds
 character(*),intent(in)::root
 integer,intent(in)::index
 real(dp),intent(out)::full(:,:)
 full=2
 end subroutine
end module
module temperature_residual_candidate
contains
 subroutine read_candidate(root,context,counts,beta,emin,x,dk,gap)
 use kinds
 character(*),intent(in)::root,context
 integer,intent(in)::counts(4)
 real(dp),intent(in)::beta,emin,x(:,:),dk(:,:)
 real(dp),intent(out)::gap(:,:)
 gap=1.e-4_dp
 end subroutine
 subroutine nonlinear_weights(x,gap,dk,beta,counts,chi)
 use kinds
 real(dp),intent(in)::x(:,:),gap(:,:),dk(:,:),beta
 integer,intent(in)::counts(2)
 real(dp),intent(out)::chi(:,:)
 chi=1
 end subroutine
end module
module temperature_residual_apply
contains
 subroutine apply_rows(root,context,first,last,previous,chi)
 use kinds
 character(*),intent(in)::root,context,previous
 integer,intent(in)::first,last
 real(dp),intent(in)::chi(:,:)
 print *,'ACTION_ROWS',first,last
 end subroutine
end module
subroutine read_file_new(need)
 logical,intent(inout)::need
end subroutine
''')
        cls.exes={}
        for version,source in (('old','temperature_residual_driver.f90'),('new','temperature_residual_driver_v2.f90')):
            exe=cls.root/(version+'.x');cls.exes[version]=exe
            subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-ffree-line-length-none','-fcheck=all',
                            str(cls.root/'stubs.f90'),str(R/source),'-o',str(exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def execute(self,version,mode=0):
        with tempfile.TemporaryDirectory(dir=self.root) as name:
            root=Path(name)
            (root/'mode.in').write_text(str(mode)+'\n')
            (root/'temperature-residual-control.in').write_text('temperature-2K-full-residual-v1\n/g\n/z\n/c\n'+
                'a'*64+'\n'+'b'*64+'\nqualification\n')
            return subprocess.run([self.exes[version]],cwd=root,capture_output=True,text=True)

    def test_frozen_driver_reproduces_early_failure_corrected_completes_lifecycle(self):
        old=self.execute('old');self.assertNotEqual(old.returncode,0,old.stdout+old.stderr)
        self.assertIn('DXQ_UNALLOCATED_AT_STDIN',old.stdout);self.assertNotIn('INIT_STATE_READY',old.stdout)
        new=self.execute('new');self.assertEqual(new.returncode,0,new.stderr)
        self.assertIn('INIT_STATE_READY',new.stdout);self.assertIn('LIFECYCLE_COMPLETE',new.stdout)
        self.assertEqual(new.stdout.count('ACTION_ROWS'),3)

    def test_corrected_driver_still_rejects_nonzero_Q_after_initialization(self):
        new=self.execute('new',1);self.assertNotEqual(new.returncode,0)
        self.assertIn('INIT_STATE_READY',new.stdout);self.assertNotIn('ACTION_ROWS',new.stdout)
        self.assertIn('Registered Q0 displacement changed',new.stderr)


if __name__=='__main__':unittest.main()
