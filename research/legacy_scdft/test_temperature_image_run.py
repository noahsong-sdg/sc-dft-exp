from pathlib import Path
import struct
import tempfile
import unittest

from temperature_image_run import readback
from temperature_z_run import expected_beta


class OrderedImageReadbackTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.context='a'*64;self.rows=[65,128]
        self.previous=self.root/'previous';self.previous.mkdir()
        for root,completed in ((self.root,128),(self.previous,64)):
            (root/'linear-image-checkpoint.meta').write_text('ordered-linear-image-checkpoint-v1; unnormalized partial sums\n'+self.context+f'\n66867 67940 67940 51 {completed}\n{expected_beta(2):.17g}\n')
            with (root/'linear-image-checkpoint.bin').open('wb') as out:out.truncate(16*67940*51)
        (self.root/'temperature-image-diagnostics.meta').write_text('temperature-2K-ordered-images-v1; unnormalized; no gap or mode\n65 128\n0 2e-13 0 0\n1\n'+self.context+'\n')
        (self.root/'temperature-image-controls.bin').write_bytes(bytes(8*612))
        (self.root/'native.log').write_text('TEMPERATURE_IMAGE_ROWS_WALL 65 128 1\nTEMPERATURE_IMAGE_UNCACHED_CHECKPOINT_PASS\n')

    def check(self):return readback(self.root,str(self.previous),self.rows,self.context)

    def test_valid_ordered_partial_checkpoint(self):
        result=self.check();self.assertEqual(result['completed'],128)
        self.assertTrue(result['prior_left_bytes_unchanged']);self.assertFalse(result['full_images_complete'])
        self.assertFalse(result['new_gap_solved'])

    def test_stale_predecessor_beta_context_width_or_completed_reject(self):
        p=self.previous/'linear-image-checkpoint.meta';original=p.read_text()
        for bad in (original.replace(f'{expected_beta(2):.17g}',f'{expected_beta(8.05):.17g}'),
                    original.replace(self.context,'b'*64),original.replace('51 64','16 64'),original.replace('51 64','51 63')):
            self.assertNotEqual(original,bad);p.write_text(bad)
            with self.assertRaises(ValueError):self.check()
            p.write_text(original)

    def test_changed_old_left_future_left_nan_or_saved_control_reject(self):
        p=self.root/'linear-image-checkpoint.bin'
        for offset,value in ((0,1.),(8*128,1.),(8*70,float('nan')),(8*64,1.),(8*67940,1.)):
            with p.open('r+b') as out:out.seek(offset);out.write(struct.pack('<d',value))
            with self.assertRaises(ValueError):self.check()
            with p.open('r+b') as out:out.seek(offset);out.write(bytes(8))

    def test_right_increment_controls_bound_shape_and_marker_reject(self):
        p=self.root/'temperature-image-controls.bin';original=p.read_bytes()
        for bad in (original[:-8],struct.pack('<d',1.)+original[8:]):
            p.write_bytes(bad)
            with self.assertRaises(ValueError):self.check()
            p.write_bytes(original)
        p=self.root/'temperature-image-diagnostics.meta';original=p.read_text()
        p.write_text(original.replace('2e-13','1e-9'))
        with self.assertRaises(ValueError):self.check()
        p.write_text(original)
        p=self.root/'native.log';p.write_text(p.read_text().replace('65 128','64 128'))
        with self.assertRaises(ValueError):self.check()

    def test_noncontiguous_or_unaligned_range_reject(self):
        for rows,previous in (([64,128],str(self.previous)),([65,129],str(self.previous)),([1,64],str(self.previous)),([65,128],'-')):
            with self.assertRaises(ValueError):readback(self.root,previous,rows,self.context)


if __name__=='__main__':unittest.main()
