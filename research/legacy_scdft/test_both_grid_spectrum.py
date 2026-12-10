import array
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from both_grid_spectrum_readback import check
from test_iterated_inverse_rows import fixture,put,get


class BothGridSpectrumTest(unittest.TestCase):
    def exercise(self,oldr,indices):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);f=fixture(base,oldr);n=132;rank=oldr+3;compact=base/'view';compact.mkdir();m=len(indices)
            for name,values in (('compact-q.bin',f['q']),('compact-u.bin',f['u'])):put(compact/name,[x for col in values for x in col])
            shutil.copy2(f['compact']/'compact-state.bin',compact/'compact-state.bin');shutil.copy2(f['compact']/'compact-state.meta',compact/'compact-state.meta')
            cfile=base/'c.bin';put(cfile,[f['c'][i][j] for j in range(n) for i in range(rank)])
            kernels=[];a=[[0.]*n for _ in range(n)];state=get(compact/'compact-state.bin');d=f['d'];w=[x/2 for x in state[2*n:3*n]];z=state[3*n:4*n]
            for j in range(65):
                for i in range(67):
                    a[j][65+i]=-((13*(i+1)+7*(j+1))%23-11)/256*w[65+i]/(1+z[j])
                    a[65+i][j]=-((17*(i+1)+5*(j+1))%29-14)/256*w[j]/(1+z[65+i])
            for row in indices:
                kernels.extend([0.]*65+[((13*(i+1)+7*row)%23-11)/256 for i in range(67)] if row<=65 else [((17*(row-65)+5*(j+1))%29-14)/256 for j in range(65)]+[0.]*67)
            kfile=base/'kernels.bin';put(kfile,kernels);indexfile=base/'indices';indexfile.write_text(''.join(f'{i}\n' for i in indices))
            reference_indices=[i for i in (1,32,64,65,26,59,69,91,125) if i in indices]
            expected=[]
            for index in indices:
                row=index-1;b=[float(row==j) for j in range(n)]
                for l,q in enumerate(f['q']):
                    coefficient=math.fsum(f['u'][k][row]*f['w'][l*rank+k] for k in range(rank))
                    for j in range(n):
                        if q[j]:b[j]+=coefficient*q[j]*d[j]
                support=[k for k,x in enumerate(b) if x]
                expected.append([float(row==j)-math.fsum(b[k]*(float(k==j)-a[k][j]*d[j]) for k in support) for j in range(n)])
            reference=base/'reference.bin';put(reference,[expected[indices.index(i)][j] for j in range(n) for i in reference_indices])
            control='both-grid-spectrum-v1\n'+'\n'.join(map(str,(compact,cfile,kfile,indexfile)))+f'\n65 67 {rank} {m}\n';(base/'both-grid-control.in').write_text(control)
            source=Path(__file__).resolve().parent/'both_grid_spectrum.f90'
            subprocess.run([shutil.which('gfortran'),'-O2','-ffp-contract=off','-fcheck=all','-ffree-line-length-none',str(source),'-llapack','-lblas','-o',str(base/'spectrum.x')],check=True,capture_output=True)
            done=subprocess.run([str(base/'spectrum.x')],cwd=base,capture_output=True,text=True);self.assertEqual(done.returncode,0,done.stderr)
            native=get(base/'row-errors.bin');dense=[expected[i][j] for j in range(n) for i in range(m)]
            self.assertLess(max(abs(a-b) for a,b in zip(native,dense)),1e-12)
            def readback():return check(base,compact,cfile,kfile,indices,[65,67,rank],reference,reference_indices)
            out=readback();self.assertEqual(out['rows'],m);self.assertFalse(out['inverse_adopted']);self.assertTrue(out['training_only'])
            if rank==66:self.assertEqual(m,88)
            for name in ('row-errors.bin','row-gram.bin','sensitivity-directions.bin','row-summary.bin'):
                path=base/name;before=path.read_bytes()
                with path.open('r+b') as stream:array.array('d',[123.]).tofile(stream)
                with self.assertRaises(ValueError):readback()
                path.write_bytes(before)
            for fault in ('rank','rows','duplicate','same-side','trailing'):
                bad=base/fault;bad.mkdir();text=control
                if fault=='rank':text=text.replace(f'65 67 {rank} {m}',f'65 67 67 {m}')
                if fault=='rows':text=text.replace(f'65 67 {rank} {m}',f'65 67 {rank} 89')
                if fault=='trailing':text+='stale\n'
                if fault=='duplicate':indexfile.write_text('1\n'*m)
                if fault=='same-side':
                    with kfile.open('r+b') as stream:array.array('d',[1.]).tofile(stream)
                (bad/'both-grid-control.in').write_text(text);done=subprocess.run([str(base/'spectrum.x')],cwd=bad,capture_output=True,text=True)
                self.assertNotEqual(done.returncode,0);self.assertFalse((bad/'row-errors.bin').exists())
                indexfile.write_text(''.join(f'{i}\n' for i in indices));put(kfile,kernels)

    def test_small_dense_BJ_and_stale_boundaries(self):self.exercise(2,[1,32,65,69,91,125])

    def test_explicit_88row_rank66_boundary(self):self.exercise(63,list(range(1,66))+list(range(66,89)))
