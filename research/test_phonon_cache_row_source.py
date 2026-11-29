from pathlib import Path
import unittest
from phonon_cache_row_source import cached_row

R=Path(__file__).resolve().parent


class SourceTests(unittest.TestCase):
    def test_exact_row_transform_retains_all_partner_sums(self):
        original=(R/'selected_field_row.f90').read_bytes()
        result=cached_row(original)
        self.assertIn('call weight_pair(cache,beta,abs(x),xp,frequency,wz,wk)',result)
        self.assertIn('z=z-partner_d(j)*gg(mode,b,k)*wz',result)
        self.assertIn('kernel=kernel+gg(mode,b,k)*wk',result)
        for line in ('z=z+partner_d(j)*calc_Zsf','image=image+kernel*chi','mapped=-image/(1._dp+z)'):
            self.assertIn(line,result)

    def test_stale_qualified_source_rejected(self):
        with self.assertRaises(ValueError):cached_row((R/'selected_field_row.f90').read_bytes()+b'\n')


if __name__=='__main__':unittest.main()
