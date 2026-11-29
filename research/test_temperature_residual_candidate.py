"""Real serialization boundary and independent nonlinear occupation checks."""
import math
from pathlib import Path
import shutil
import struct
import subprocess
import unittest

import test_temperature_candidate_driver as fixtures
from temperature_candidate_readback import occupation
from temperature_z_run import expected_beta

R=Path(__file__).resolve().parent


class ResidualCandidateTests(fixtures.TemperatureCandidateDriverTests):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        flags=[shutil.which('gfortran'),'-O2','-ffree-line-length-none','-fcheck=all']
        cls.exe=cls.root/'candidate-v2.x'
        subprocess.run(flags+[str(cls.root/'kinds.f90'),str(cls.root/'constants.f90'),str(R/'reduced_nonlinear_core.f90'),
                             str(R/'temperature_candidate_driver_v2.f90'),'-llapack','-lblas','-o',str(cls.exe)],
                       cwd=cls.root,check=True,capture_output=True)
        (cls.root/'handoff.f90').write_text('''program handoff
 use temperature_residual_candidate
 use kinds
 use constants
 implicit none
 character(1024)::root,line
 real(dp)::x(1,2),dk(1,2),gap(1,2),chi(1,2),beta
 integer::unit
 call get_command_argument(1,root)
 beta=1._dp/(2._dp*K_BOLTZMANN_RY)
 call get_command_argument(2,line)
 if(trim(line)=='old')beta=1._dp/(8.05_dp*K_BOLTZMANN_RY)
 x=0;dk=1
 call read_candidate(trim(root),repeat('a',64),[1,1,1,1],beta,1.e-7_dp,x,dk,gap)
 call nonlinear_weights(x,gap,dk,beta,[1,1],chi)
 open(newunit=unit,file=trim(root)//'/handoff.bin',access='stream',form='unformatted',status='replace')
 write(unit)gap,chi
 close(unit)
end program
''')
        cls.handoff=cls.root/'handoff.x'
        subprocess.run(flags+[str(cls.root/'kinds.f90'),str(cls.root/'constants.f90'),str(R/'temperature_residual_candidate.f90'),
                             str(cls.root/'handoff.f90'),'-o',str(cls.handoff)],cwd=cls.root,check=True,capture_output=True)
        (cls.root/'weights.f90').write_text('''program weights
 use temperature_residual_candidate
 use kinds
 implicit none
 real(dp)::x(5,2),gap(5,2),dk(5,2),chi(5,2),beta
 integer::unit
 open(newunit=unit,file='weights.in',access='stream',form='unformatted',status='old')
 read(unit)x,gap,dk,beta
 close(unit)
 call nonlinear_weights(x,gap,dk,beta,[4,5],chi)
 open(newunit=unit,file='weights.out',access='stream',form='unformatted',status='replace')
 write(unit)chi
 close(unit)
end program
''')
        cls.weights=cls.root/'weights.x'
        subprocess.run(flags+[str(cls.root/'kinds.f90'),str(cls.root/'constants.f90'),str(R/'temperature_residual_candidate.f90'),
                             str(cls.root/'weights.f90'),'-o',str(cls.weights)],cwd=cls.root,check=True,capture_output=True)

    def candidate(self):
        done,root=self.execute();self.assertEqual(done.returncode,0,done.stderr)
        return root

    def hand(self,root,mode=''):
        return subprocess.run([self.handoff,root,mode],cwd=self.root,capture_output=True,text=True)

    def test_actual_handoff_and_stale_temperature(self):
        root=self.candidate();done=self.hand(root);self.assertEqual(done.returncode,0,done.stderr)
        a,b,c,d=struct.unpack('<4d',(root/'handoff.bin').read_bytes())
        self.assertEqual((a,b),struct.unpack('<8d',(root/'temperature-candidate.bin').read_bytes())[4:6])
        for gap,chi in ((a,c),(b,d)):
            self.assertAlmostEqual(chi,.5*math.tanh(expected_beta(2)*gap/2),delta=1e-16)
        self.assertNotEqual(self.hand(root,'old').returncode,0)

    def test_stale_metadata_rejects(self):
        root=self.candidate();path=root/'temperature-candidate.meta';original=path.read_text();lines=original.splitlines()
        changes=[(0,'old-gap-schema'),(1,'1 1 1 1 65 2'),(2,' '.join([str(expected_beta(8.05)),*lines[2].split()[1:]])),
                 (3,'b'*64),(4,' '.join(['1','4','1e-8',*lines[4].split()[3:]]))]
        for index,value in changes:
            bad=lines.copy();bad[index]=value;path.write_text('\n'.join(bad)+'\n')
            self.assertNotEqual(self.hand(root).returncode,0,(index,value))
        path.write_text(original+'extra\n');self.assertNotEqual(self.hand(root).returncode,0)

    def test_nonfinite_truncated_and_changed_payload_rejects(self):
        root=self.candidate();path=root/'temperature-candidate.bin';raw=path.read_bytes()
        for payload in (raw[:-8],raw+bytes(8),struct.pack('<d',float('nan'))+raw[8:]):
            path.write_bytes(payload);self.assertNotEqual(self.hand(root).returncode,0)
        values=list(struct.unpack('<8d',raw));values[-1]*=1.01
        path.write_bytes(struct.pack('<8d',*values));self.assertNotEqual(self.hand(root).returncode,0)

    def weights_run(self,x,gap,dk,beta):
        (self.case/'weights.in').write_bytes(struct.pack('<31d',*x,*gap,*dk,beta))
        return subprocess.run([self.weights],cwd=self.case,capture_output=True,text=True)

    def test_occupation_exponential_and_linear_ratio_identities(self):
        x=[0,1e-8,-.02,.3,0,0,-1e-7,.04,-.1,2]
        gap=[0,-1e-5,2e-4,-1e-4,0,1e-4,0,-2e-5,1e-6,2e-4]
        dk=[1,2,.1,4,0,3,1,2,.5,.2];beta=expected_beta(2)
        done=self.weights_run(x,gap,dk,beta);self.assertEqual(done.returncode,0,done.stderr)
        for a,b,w,result in zip(x,gap,dk,struct.unpack('<10d',(self.case/'weights.out').read_bytes())):
            energy=math.hypot(a,b)
            expected=0 if energy==0 else w/2*b/energy*(-math.expm1(-beta*energy))/(1+math.exp(-beta*energy))
            self.assertAlmostEqual(result,expected,delta=2e-15)
            linear=w*beta/4 if a==0 else w/2*math.tanh(beta*abs(a)/2)/abs(a)
            self.assertAlmostEqual(result,linear*occupation(a,b,beta),delta=2e-15)

    def test_occupation_invalid_temperature_nonfinite_and_padding_rejects(self):
        x=[0.]*10;gap=[1e-4]*10;gap[4]=0;dk=[1.]*10;dk[4]=0
        for beta in (0,-1,float('nan')):
            self.assertNotEqual(self.weights_run(x,gap,dk,beta).returncode,0)
        gap[4]=1e-4;self.assertNotEqual(self.weights_run(x,gap,dk,expected_beta(2)).returncode,0)
        gap[4]=0;x[0]=float('nan');self.assertNotEqual(self.weights_run(x,gap,dk,expected_beta(2)).returncode,0)


if __name__=='__main__':unittest.main()
