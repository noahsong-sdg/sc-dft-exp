from pathlib import Path
import tempfile
import unittest

from coarse_interpolation_probe import HEADER, read_result, routine, source


class CoarseInterpolationProbeTest(unittest.TestCase):
    def test_complete_normalized_coefficients_and_stale_or_wrong_output(self):
        rows=[f'{i} 1248 59904 0 1 8 48 384 1248' for i in range(1,513)]
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'coarse-interpolation.txt'
            p.write_text('\n'.join([HEADER,*rows])+'\n')
            result=read_result(p)
            self.assertEqual(result['direct_assignments'],638976)
            self.assertEqual(result['coefficient_cross_product_max_error'],0)
            for data in ([HEADER,*rows[:-1]],[HEADER,*rows,rows[-1]],['old schema',*rows],
                         [HEADER,rows[0].replace('59904 0','59904 1'),*rows[1:]],
                         [HEADER,rows[0].replace(' 1 8 ',' 0 8 '),*rows[1:]],
                         [HEADER,rows[1],*rows[1:]]):
                p.write_text('\n'.join(data)+'\n')
                with self.assertRaises(ValueError):read_result(p)

    def test_unique_exact_routine_and_changed_source(self):
        body='SUBROUTINE sample(x)\nEND SUBROUTINE sample\n'
        self.assertEqual(routine(body,'sample'),body)
        for text in ('',body+body):
            with self.assertRaises(ValueError):routine(text,'sample')
        with self.assertRaises(ValueError):source(b'changed rotation',b'changed tetra','driver')


if __name__=='__main__':unittest.main()
