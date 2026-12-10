from array import array
from pathlib import Path
import tempfile
import unittest
from temperature_z_run import expected_beta
from temperature_z_segment import interval,readback


class SegmentTests(unittest.TestCase):
    def fixture(self,root,completed,context='a'*64,beta=None):
        beta=expected_beta(2) if beta is None else beta
        root.mkdir();values=array('d',[0.]*(2*67940));values[0]=1.;values[-1]=2.
        (root/'z-checkpoint.meta').write_text('ordered-Z-checkpoint-v1; partial sums, not full Z\n'
            +context+f'\n66867 67940 67940 {completed}\n{beta!r}\n')
        (root/'z-checkpoint.bin').write_bytes(values.tobytes())
        return values

    def console(self,root,last):
        (root/'native.log').write_text('TEMPERATURE_Z_CHECKPOINT_PASS\n'
            +f'Z_SWEEP_ROWS_WALL 257 {last} 1.0\nTEMPERATURE_Z_CONTEXT 2 {expected_beta(2)!r} 257 {last}\n')

    def test_contiguous_bounds_and_stale_temperature(self):
        previous=dict(counts=[66867,67940,67940],beta=expected_beta(2),completed=256)
        self.assertEqual(interval(previous,[257,8448]),(257,8448))
        for rows in ([256,8448],[258,8448],[257,8449],[257,256],[257,66868]):
            with self.assertRaises(ValueError):interval(previous,rows)
        with self.assertRaises(ValueError):interval(dict(previous,beta=expected_beta(8.05)),[257,8448])

    def test_partial_readback_preserves_completed_left_and_rejects_stale_context(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/'previous';b=Path(tmp)/'next'
            self.fixture(a,256);values=self.fixture(b,8448);self.console(b,8448)
            result=readback(b,a,[257,8448],'a'*64)
            self.assertFalse(result['ordered_sweep_complete']);self.assertFalse(result['full_Z_qualified'])
            values[0]=3.;(b/'z-checkpoint.bin').write_bytes(values.tobytes())
            with self.assertRaises(ValueError):readback(b,a,[257,8448],'a'*64)
            values[0]=1.;(b/'z-checkpoint.bin').write_bytes(values.tobytes())
            p=b/'z-checkpoint.meta';old=p.read_text()
            for bad in (old.replace('a'*64,'b'*64),old.replace(repr(expected_beta(2)),repr(expected_beta(4)))):
                p.write_text(bad)
                with self.assertRaises(ValueError):readback(b,a,[257,8448],'a'*64)
            p.write_text(old);(b/'full-z.bin').write_bytes(b'')
            with self.assertRaises(ValueError):readback(b,a,[257,8448],'a'*64)

    def test_completed_export_requires_exact_binary_and_beta(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/'previous';b=Path(tmp)/'next'
            self.fixture(a,66560);self.fixture(b,66867)
            (b/'native.log').write_text('TEMPERATURE_Z_CHECKPOINT_PASS\nCHECKED_FULL_Z_FS 1 1 1 1\n'
                +f'Z_SWEEP_ROWS_WALL 66561 66867 1.0\nTEMPERATURE_Z_CONTEXT 2 {expected_beta(2)!r} 66561 66867\n')
            (b/'full-z.bin').write_bytes((b/'z-checkpoint.bin').read_bytes())
            meta='native-Z-v1; binary64 Fortran order\n66867 67940 67940 100 1\n'+f'{expected_beta(2)!r} 1e-7 1e-7 .2 1 1 1 1\nF\n'
            (b/'full-z.meta').write_text(meta)
            result=readback(b,a,[66561,66867],'a'*64)
            self.assertTrue(result['ordered_sweep_complete']);self.assertFalse(result['full_Z_qualified'])
            for text in (meta.replace(repr(expected_beta(2)),repr(expected_beta(8.05))),meta[:30]):
                (b/'full-z.meta').write_text(text)
                with self.assertRaises(ValueError):readback(b,a,[66561,66867],'a'*64)
            (b/'full-z.meta').write_text(meta);(b/'full-z.bin').write_bytes(b'wrong')
            with self.assertRaises(ValueError):readback(b,a,[66561,66867],'a'*64)


if __name__=='__main__':unittest.main()
