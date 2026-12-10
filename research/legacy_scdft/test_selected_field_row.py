"""Independent analytic fixtures for row contraction; NOT real-kernel qualification."""
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

R=Path(__file__).resolve().parent
MOCK='''module kinds
 use iso_fortran_env, only: dp=>real64
end module
module sctk_val
 integer :: nci=2
end module
module sctk_kernel_weight
 use kinds
contains
 function Kweight(beta,x,y,w) result(v)
 real(dp) :: beta,x,y,w,v
 v=beta+x+2*y+3*w
 end function
 function Zweight(beta,x,y,w) result(v)
 real(dp) :: beta,x,y,w,v
 v=(beta+2*x+y+w)/100
 end function
 function calc_Kel(x,c) result(v)
 real(dp) :: x,c(:),v
 v=x+c(1)+2*c(2)
 end function
 function calc_Zsf(x,c) result(v)
 real(dp) :: x,c(:),v
 v=(x+3*c(1)+c(2))/100
 end function
end module
'''
CALLER='''program test
 use kinds
 use selected_field_row
 implicit none
 real(dp) :: vx(4),d(4),gap(4),vc(4,26,2),gg(3,6:7,2),omega(3,2),z,image,mapped
 integer :: cells(4),bands(4),k,b,c,mode
 character(30) :: arg
 vx=[-.2_dp,0._dp,.3_dp,0._dp];d=[.5_dp,-.25_dp,.125_dp,.75_dp]
 gap=[.02_dp,.01_dp,.03_dp,0._dp];cells=[1,2,1,2];bands=[6,7,26,1]
 do k=1,2
 do b=1,26
 do c=1,4
 vc(c,b,k)=real(c+10*b+100*k,dp)/1000
 end do
 end do
 do b=6,7
 do mode=1,3
 gg(mode,b,k)=real(mode+b+k,dp)/1000
 end do
 end do
 omega(:,k)=[.01_dp,.02_dp,.03_dp]*k
 end do
 call get_command_argument(1,arg)
 select case(trim(arg))
 case('channel');call evaluate_row(2._dp,-.1_dp,vx,d,gap,cells,bands,vc(:2,:,:),gg,omega,.02_dp,z,image,mapped)
 case('index');cells(1)=3
 case('band');bands(1)=27
 case('alignment');call evaluate_row(2._dp,-.1_dp,vx,d(:3),gap,cells,bands,vc,gg,omega,.02_dp,z,image,mapped)
 end select
 call evaluate_row(2._dp,-.1_dp,vx,d,gap,cells,bands,vc,gg,omega,.02_dp,z,image,mapped)
 print '(3es26.17e3)',z,image,mapped
end program
'''


@unittest.skipUnless(shutil.which('gfortran'),'Native fixture compiler required')
class RowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        (cls.root/'mock.f90').write_text(MOCK);(cls.root/'caller.f90').write_text(CALLER)
        cls.exe=cls.root/'row.x'
        subprocess.run(['gfortran','-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',
                        str(cls.root/'mock.f90'),str(R/'selected_field_row.f90'),str(cls.root/'caller.f90'),
                        '-o',str(cls.exe)],cwd=cls.root,check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def test_signed_weights_channels_all_bands_cutoff_and_zero_energy(self):
        z=0.;image=0.
        for xp,d,gap,k,b in zip((-.2,0.,.3,0.),(.5,-.25,.125,.75),(.02,.01,.03,0.),(1,2,1,2),(6,7,26,1)):
            coeff=[(c+10*b+100*k)/1000 for c in range(1,5)]
            z+=d*(.1+abs(xp)+3*coeff[2]+coeff[3])/100
            kernel=0.
            if b in (6,7):
                for mode in range(1,4):
                    omega=.01*mode*k
                    if omega<.02:continue
                    gg=(mode+b+k)/1000
                    z-=d*gg*(2+.2+abs(xp)+omega)/100
                    kernel+=gg*(2+.1+2*abs(xp)+3*omega)
            kernel+=.1+abs(xp)+coeff[0]+2*coeff[1]
            e=math.sqrt(xp*xp+gap*gap)
            chi=2*d*gap/4 if e==0 else .5*d*gap*math.tanh(e)/e
            image+=kernel*chi
        done=subprocess.run([self.exe],cwd=self.root,check=True,capture_output=True,text=True)
        values=list(map(float,done.stdout.split()))
        for got,want in zip(values,(z,image,-image/(1+z))):self.assertAlmostEqual(got,want,places=15)

    def test_invalid_channels_alignment_and_indices_reject(self):
        for arg in ('channel','alignment','index','band'):
            with self.subTest(arg=arg):
                done=subprocess.run([self.exe,arg],cwd=self.root,capture_output=True)
                self.assertNotEqual(done.returncode,0)


if __name__=='__main__':unittest.main()
