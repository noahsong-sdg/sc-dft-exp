from pathlib import Path
import struct
import tempfile
import unittest

from temperature_mode_readback import readback,N,RANK
from temperature_z_run import expected_beta


class FreshModeReadbackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name)
        cls.mode=cls.root/'mode';cls.checkpoint=cls.root/'checkpoint';cls.trials=cls.root/'trials';cls.z=cls.root/'Z';cls.geometry=cls.root/'geometry'
        for p in (cls.mode,cls.checkpoint,cls.trials,cls.z,cls.geometry):p.mkdir()
        cls.context='a'*64;beta=expected_beta(2)
        (cls.mode/'basis.meta').write_text(f'tc-basis-v1\n{N} 51\n{beta:.17g}\n'+cls.context+'\n100 10 10 2 66867 67940\n')
        (cls.checkpoint/'linear-image-checkpoint.meta').write_text('ordered-linear-image-checkpoint-v1; unnormalized partial sums\n'+cls.context+f'\n66867 67940 67940 51 66867\n{beta:.17g}\n')
        (cls.mode/'selected.meta').write_text('0 51\n')
        (cls.mode/'ritz.meta').write_text('tc-ritz-v1; index real imag normalized-residual channel avg1 avg2 margin\n'+''.join(f'{j} 0 0 0 0 0 0 0\n' for j in range(1,52)))
        (cls.mode/'native.log').write_text('TEMPERATURE_2K_FRESH_RITZ_COMPUTATION_PASS\n')
        (cls.z/'full-z.meta').write_text(f'native-Z-v1; binary64 Fortran order\n66867 67940 67940 100 1\n{beta:.17g} 1 1 1 1 1 1 1\nF\n')
        for p,size in ((cls.mode/'basis.bin',16*N*51),(cls.trials/'trial-Q.bin',8*N*51),
                       (cls.checkpoint/'linear-image-checkpoint.bin',8*N*51),(cls.z/'full-z.bin',8*N)):
            with p.open('wb') as out:out.truncate(size)
        for p in (cls.mode/'basis.bin',cls.trials/'trial-Q.bin'):
            with p.open('r+b') as out:
                for j in range(51):out.seek(8*(N*j+j));out.write(struct.pack('<d',1.))
        with (cls.mode/'basis.bin').open('r+b') as out:
            out.seek(8*N*51);chunk=struct.pack('<d',-0.)*8192;remaining=8*N*51
            while remaining:take=min(remaining,len(chunk));out.write(chunk[:take]);remaining-=take
        (cls.geometry/'native-init.meta').write_text('native-init-v1; arrays are native binary64/int32, Fortran order\n66867 67940 67940 100 1 26 1\n1 1e-7 1e-7 1 1 1 1\nT\n')
        with (cls.geometry/'native-init.bin').open('wb') as out:
            out.truncate(16*100+96*67940)
            for i in (0,67940):out.seek(16*100+16*N+8*i);out.write(struct.pack('<d',1.))

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def check(self):return readback(self.mode,self.checkpoint,self.trials,self.z,self.geometry,self.context)

    def corrupt(self,path,bad,match=None):
        original=path.read_bytes();self.assertNotEqual(original,bad);path.write_bytes(bad)
        try:
            with self.assertRaisesRegex(ValueError,match or '.') :self.check()
        finally:path.write_bytes(original)

    def test_computation_without_conventional_mode_is_not_a_qualified_seed(self):
        result=self.check();self.assertTrue(result['fresh_Ritz_computation_verified'])
        self.assertTrue(result['all_images_once_normalized_bitwise']);self.assertFalse(result['gap_seed_qualified'])
        self.assertEqual(result['selected_index'],0)

    def test_old_temperature_context_rank_and_incomplete_image_rejected(self):
        p=self.mode/'basis.meta';original=p.read_bytes()
        for bad in (original.replace(f'{expected_beta(2):.17g}'.encode(),f'{expected_beta(8.05):.17g}'.encode()),
                    original.replace(self.context.encode(),b'b'*64),original.replace(b'135880 51',b'135880 16')):
            self.corrupt(p,bad)
        p=self.checkpoint/'linear-image-checkpoint.meta';self.corrupt(p,p.read_bytes().replace(b'51 66867',b'51 66866'))
        p=self.z/'full-z.meta';self.corrupt(p,p.read_bytes().replace(f'{expected_beta(2):.17g}'.encode(),b'1'))

    def test_changed_q_and_missing_or_double_normalization_rejected(self):
        p=self.mode/'basis.bin'
        for offset,value,match in ((0,0.,'Q-only'),(8*N*51,0.,'exactly once'),(8*N*51,float('nan'),'exactly once')):
            with p.open('r+b') as out:out.seek(offset);old=out.read(8);out.seek(offset);out.write(struct.pack('<d',value))
            try:
                with self.assertRaisesRegex(ValueError,match):self.check()
            finally:
                with p.open('r+b') as out:out.seek(offset);out.write(old)

    def test_nonzero_images_require_one_normalization(self):
        changes=[(self.z/'full-z.bin',0,1.),(self.checkpoint/'linear-image-checkpoint.bin',0,4.),
                 (self.mode/'basis.bin',8*N*51,-2.)]
        originals=[];ritz=self.mode/'ritz.meta';old_ritz=ritz.read_bytes()
        ritz.write_bytes(old_ritz.replace(b'1 0 0 0 0 0 0 0\n',b'1 -2 0 0 -1 1 0 0\n',1))
        try:
            for path,offset,value in changes:
                with path.open('r+b') as out:
                    out.seek(offset);originals.append((path,offset,out.read(8)));out.seek(offset);out.write(struct.pack('<d',value))
            self.assertTrue(self.check()['all_images_once_normalized_bitwise'])
            for wrong in (4.,1.):
                with (self.mode/'basis.bin').open('r+b') as out:out.seek(8*N*51);out.write(struct.pack('<d',wrong))
                with self.assertRaisesRegex(ValueError,'exactly once'):self.check()
        finally:
            ritz.write_bytes(old_ritz)
            for path,offset,value in originals:
                with path.open('r+b') as out:out.seek(offset);out.write(value)

    def test_saved_residual_cannot_substitute_for_full_image_recombination(self):
        selected=self.mode/'selected.meta';ritz=self.mode/'ritz.meta';old_selected=selected.read_bytes();old_ritz=ritz.read_bytes()
        selected.write_text('1 51\n2 0\n');ritz.write_bytes(old_ritz.replace(b'1 0 0 0 0 0 0 0\n',b'1 2 0 0 1 1 1 0\n',1))
        with (self.mode/'selected.bin').open('wb') as out:out.truncate(16*N);out.seek(0);out.write(struct.pack('<d',1.))
        (self.mode/'selected-coefficients.bin').write_bytes(struct.pack('<51d',1.,*([0.]*50)))
        try:
            with self.assertRaisesRegex(ValueError,'recombination'):self.check()
        finally:
            selected.write_bytes(old_selected);ritz.write_bytes(old_ritz)
            (self.mode/'selected.bin').unlink();(self.mode/'selected-coefficients.bin').unlink()

    def test_fresh_conventional_mode_and_strict_seed_residual_boundary(self):
        import math
        selected=self.mode/'selected.meta';ritz=self.mode/'ritz.meta'
        old_selected=selected.read_bytes();old_ritz=ritz.read_bytes();originals=[]
        q=math.sqrt(.5)
        def put(path,offset,value):
            with path.open('r+b') as out:
                out.seek(offset);originals.append((path,offset,out.read(8)))
                out.seek(offset);out.write(struct.pack('<d',value))
        try:
            for path in (self.mode/'basis.bin',self.trials/'trial-Q.bin'):
                for i in (0,67940):put(path,8*i,q)
            for i in (0,67940):
                put(self.checkpoint/'linear-image-checkpoint.bin',8*i,-2*q)
                put(self.mode/'basis.bin',8*(N*RANK+i),2*q)
            (self.mode/'selected-coefficients.bin').write_bytes(struct.pack('<51d',1.,*([0.]*50)))
            for error in (0.,1e-8):
                relative=error/math.sqrt(4+error*error)
                selected.write_text(f'1 51\n2 {relative:.17g}\n')
                ritz.write_bytes(old_ritz.replace(b'1 0 0 0 0 0 0 0\n',f'1 2 0 {relative:.17g} 1 {q:.17g} {q:.17g} 0\n'.encode(),1))
                with (self.mode/'selected.bin').open('wb') as out:
                    out.truncate(16*N)
                    for i in (0,67940):out.seek(8*i);out.write(struct.pack('<d',q))
                    out.seek(8*(N+100));out.write(struct.pack('<d',error))
                if error:
                    put(self.checkpoint/'linear-image-checkpoint.bin',8*100,-error)
                    put(self.mode/'basis.bin',8*(N*RANK+100),error)
                result=self.check()
                self.assertTrue(result['fresh_Ritz_computation_verified'])
                self.assertEqual(result['gap_seed_qualified'],error==0)
                self.assertAlmostEqual(result['independent_selected_residual'],relative,places=15)
        finally:
            selected.write_bytes(old_selected);ritz.write_bytes(old_ritz)
            for path,offset,value in reversed(originals):
                with path.open('r+b') as out:out.seek(offset);out.write(value)
            for name in ('selected.bin','selected-coefficients.bin'):
                (self.mode/name).unlink(missing_ok=True)


if __name__=='__main__':unittest.main()
