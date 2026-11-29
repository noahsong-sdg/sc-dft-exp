from array import array
from pathlib import Path
import tempfile
import unittest
from phonon_cache_rows_run import readback


class ReadbackTests(unittest.TestCase):
    def test_exact_abba_and_stale_incomplete_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);payload=array('d',range(48)).tobytes()*4
            (root/'values.bin').write_bytes(payload)
            timings='1 2.0 0 0\n2 1.0 2600000 71296\n3 1.0 2600000 71296\n4 2.0 0 0\n'
            (root/'timings.txt').write_text(timings)
            result=readback(root)
            self.assertEqual(result['selected_rows_speed_ratio'],2)
            self.assertFalse(result['full_Z_speedup_proven'])
            for data in (payload[:-8],payload[:-1]+b'\xff'):
                (root/'values.bin').write_bytes(data)
                with self.assertRaises(ValueError):readback(root)
            (root/'values.bin').write_bytes(payload)
            for text in (timings.replace('71296','71295'),timings[:-12],timings.replace('1.0','nan')):
                (root/'timings.txt').write_text(text)
                with self.assertRaises(ValueError):readback(root)


if __name__=='__main__':unittest.main()
