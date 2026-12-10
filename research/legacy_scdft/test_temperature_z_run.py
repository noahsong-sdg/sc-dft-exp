from array import array
from pathlib import Path
import tempfile
import unittest
from temperature_z_run import expected_beta,readback


class ReadbackTests(unittest.TestCase):
    def test_native_beta_matches_existing_anchor(self):
        self.assertEqual(expected_beta(8.05),19613.355577892344)

    def test_partial_and_split_context_and_stale_beta_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'split').mkdir();context='a'*64;beta=expected_beta(2)
            values=array('d',[0.]*(2*67940));values[0]=1.;values[-1]=2.
            header='ordered-Z-checkpoint-v1; partial sums, not full Z\n'
            for folder,completed in ((root,256),(root/'split',128)):
                (folder/'z-checkpoint.meta').write_text(header+context+f'\n66867 67940 67940 {completed}\n{beta!r}\n')
                (folder/'z-checkpoint.bin').write_bytes(values.tobytes())
            log='TEMPERATURE_Z_DIRECT_BITWISE_PASS\nZ_SWEEP_SPLIT_BITWISE_PASS\nTEMPERATURE_Z_CHECKPOINT_PASS\n'
            log+=f'Z_SWEEP_ROWS_WALL 1 256 1.0\nTEMPERATURE_Z_CONTEXT 2 {beta!r} 1 256\n'
            (root/'native.log').write_text(log)
            result=readback(root,context,2)
            self.assertFalse(result['full_Z_qualified'])
            for folder in (root,root/'split'):
                p=folder/'z-checkpoint.meta';old=p.read_text()
                for bad in (old.replace(repr(beta),repr(expected_beta(8.05))),old.replace(context,'b'*64)):
                    p.write_text(bad)
                    with self.assertRaises(ValueError):readback(root,context,2)
                p.write_text(old)
            for bad in (log.replace('DIRECT_BITWISE_PASS','DIRECT_FAIL'),log.replace('1.0','nan')):
                (root/'native.log').write_text(bad)
                with self.assertRaises(ValueError):readback(root,context,2)


if __name__=='__main__':unittest.main()
