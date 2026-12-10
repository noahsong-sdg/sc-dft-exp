from array import array
from pathlib import Path
import tempfile
import unittest
from z_path_profile_source import cached_prefix
from z_path_profile_run import readback

R=Path(__file__).resolve().parent


class ProfileTests(unittest.TestCase):
    def test_only_native_import_changes(self):
        original=(R/'portable_gap/prefix_operator.f90').read_bytes()
        new=cached_prefix(original)
        self.assertEqual(original.decode().split('  IMPLICIT NONE')[1],new.split('  IMPLICIT NONE')[1])
        self.assertIn('Zweight => cached_z',new)
        with self.assertRaises(ValueError):cached_prefix(original+b'\n')

    def test_counts_payload_and_stale_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            payload=array('d',[0.]*(2*67940));payload[0]=1.
            (root/'ordered-z.bin').write_bytes(payload.tobytes())
            lines=[]
            for i in range(1,7):
                counts=(1300000,35648) if i in (2,3) else (0,0)
                zh,zm=(0,0) if i==6 else (270000,1760)
                lines.append(f'{i} 1.0 {counts[0]} {counts[1]} {zh} {zm} 0 100 53215232')
            text='\n'.join(lines)+'\n';(root/'profile.txt').write_text(text)
            result=readback(root)
            self.assertEqual(result['selected_ordered_Z_speed_ratio'],1.)
            self.assertFalse(result['full_Z_speedup_proven'])
            for bad in (text.replace('35648','35647'),text.replace('1.0','nan'),text.rsplit('\n',2)[0]):
                (root/'profile.txt').write_text(bad)
                with self.assertRaises(ValueError):readback(root)
            (root/'profile.txt').write_text(text);payload[100]=1.
            (root/'ordered-z.bin').write_bytes(payload.tobytes())
            with self.assertRaises(ValueError):readback(root)


if __name__=='__main__':unittest.main()
