import tempfile
from pathlib import Path
import unittest
from offgrid_field_readback import analyze,expansion,periodic_interactions


class OffgridReadbackTests(unittest.TestCase):
    def setUp(self):
        self.registration=dict(beta=100.,xi_ry=.01,endpoint_references=[
            dict(Z=2.,normalized_map_ry=.001),dict(Z=3.,normalized_map_ry=.002)])
        self.lines=[]
        for tr in (1,2):
            for p in range(1,9):
                fraction={1:0,2:.25,3:.5,4:.75,5:1,6:.25,7:.5,8:.75}[p]
                z=2+fraction;gap=.001+.001*fraction
                self.lines.append(f'{tr} {p} {z:.17g} {-gap*(1+z):.17g} {gap:.17g}')
        self.expansion=[f'{tr} {p} 48 384 0 1 100' for tr in (1,2) for p in range(1,9)]

    def test_periodicity_tr_endpoints_and_linear_diagnostic(self):
        result=analyze('\n'.join(self.lines),self.registration)
        self.assertEqual(len(result['rows']),16)
        self.assertTrue(all(abs(r['gap_difference_ry'])<1e-18 for r in result['local_diagnostic']))
        self.assertEqual(len(expansion('\n'.join(self.expansion))),16)

    def test_wrong_endpoint_periodic_copy_and_normalization_reject(self):
        for index,new in ((0,'1 1 2 -.006 .002'),(5,'1 6 3 -.008 .002'),(2,'1 3 2.5 -.1 .0015')):
            lines=list(self.lines);lines[index]=new
            with self.subTest(index=index),self.assertRaises(ValueError):analyze('\n'.join(lines),self.registration)
        for lines in (self.lines[:-1],self.lines+[self.lines[0]],['1 1 nan 0 0']+self.lines[1:]):
            with self.assertRaises(ValueError):analyze('\n'.join(lines),self.registration)

    def test_nonconvex_uncovered_duplicate_missing_expansions_reject(self):
        for lines in (self.expansion[:-1],self.expansion+[self.expansion[0]],
                      ['1 1 0 384 0 1 100']+self.expansion[1:],
                      ['1 1 48 384 -.1 1 100']+self.expansion[1:]):
            with self.assertRaises(ValueError):expansion('\n'.join(lines))

    def test_exact_periodic_bytes_and_stale_size(self):
        blocks=[bytes([p])*4 for p in range(16)]
        for tr in (0,1):
            for original,copy in ((1,5),(2,6),(3,7)):blocks[tr*8+copy]=blocks[tr*8+original]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'data.bin';p.write_bytes(b''.join(blocks));self.assertTrue(periodic_interactions(p,4))
            blocks[5]=b'xxxx';p.write_bytes(b''.join(blocks))
            with self.assertRaises(ValueError):periodic_interactions(p,4)
            p.write_bytes(b'old')
            with self.assertRaises(ValueError):periodic_interactions(p,4)


if __name__=='__main__':unittest.main()
