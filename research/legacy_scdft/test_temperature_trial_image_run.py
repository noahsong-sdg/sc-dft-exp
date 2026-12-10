from pathlib import Path
import struct
import tempfile
import unittest

from temperature_trial_image_run import BLOCKS,HEADER,readback
from temperature_z_run import expected_beta


class PartialImageReadbackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.root=Path(cls.temp.name);cls.z=cls.root/'Z';cls.z.mkdir()
        cls.context='a'*64;beta=expected_beta(2)
        (cls.root/'trial-image.meta').write_text(HEADER+f'\n66867 67940 67940 51\n{beta:.17g}\n0 2e-13 0 0\n1 1 1 1\n'+cls.context+'\n')
        (cls.z/'full-z.meta').write_text(f'native-Z-v1; binary64 Fortran order\n66867 67940 67940 100 1\n{beta:.17g} 1 1 1 1 1 1 1\nF\n')
        for path,size in ((cls.z/'full-z.bin',16*67940),(cls.root/'trial-image-partial.bin',16*67940*51),
                          (cls.root/'trial-image-controls.bin',8*2448)):
            with path.open('wb') as out:out.truncate(size)
        (cls.root/'native.log').write_text('TEMPERATURE_2K_TRIAL_IMAGE_UNCACHED_PASS\n'+''.join(f'TRIAL_IMAGE_BLOCK_WALL {a} {b} 1\n' for a,b in BLOCKS))

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    def check(self):return readback(self.root,self.z,self.context)

    def corrupt(self,path,bad):
        original=path.read_bytes();self.assertNotEqual(original,bad);path.write_bytes(bad)
        try:
            with self.assertRaises(ValueError):self.check()
        finally:path.write_bytes(original)

    def test_registered_51column_partial_only_domain(self):
        r=self.check();self.assertEqual(r['trial_columns'],51)
        self.assertTrue(r['partial_images_only']);self.assertFalse(r['new_gap_solved'])

    def test_stale_beta_wrong_context_old_width_and_loosened_bound_reject(self):
        p=self.root/'trial-image.meta';old=p.read_bytes()
        for bad in (old.replace(f'{expected_beta(2):.17g}'.encode(),f'{expected_beta(8.05):.17g}'.encode()),
                    old.replace(self.context.encode(),b'b'*64),old.replace(b'67940 51',b'67940 16'),
                    old.replace(b'0 2e-13 0 0',b'0 1e-9 0 0')):
            self.corrupt(p,bad)
        p=self.root/'native.log';self.corrupt(p,p.read_bytes().replace(b'16717',b'16718'))

    def test_corrupt_controls_and_uncomputed_image_reject(self):
        p=self.root/'trial-image-controls.bin';old=p.read_bytes()
        self.corrupt(p,struct.pack('<d',1.)+old[8:])
        p=self.root/'trial-image-partial.bin'
        with p.open('r+b') as out:out.seek(8*1000);out.write(struct.pack('<d',1.))
        try:
            with self.assertRaisesRegex(ValueError,'uncomputed'):self.check()
        finally:
            with p.open('r+b') as out:out.seek(8*1000);out.write(bytes(8))


if __name__=='__main__':unittest.main()
