import unittest
from selected_field_readback import expansion_readback,rows_readback


class FieldReadbackTests(unittest.TestCase):
    def setUp(self):
        self.references=[dict(Z=2.+j,unnormalized_map=-(3.+j)*1e-5,normalized_map_ry=1e-5) for j in range(4)]
        self.lines=[f'{tr} {arm} {j+1} {ref["Z"]} {ref["unnormalized_map"]} {ref["normalized_map_ry"]}'
                    for tr in (1,2) for arm in (1,2) for j,ref in enumerate(self.references)]
        self.expansions=[f'{tr} {cell} 0 1e-15 2e-15 1 2 3' for tr in (1,2) for cell in (1,512)]

    def test_exact_coverage_and_predeclared_bounds(self):
        result=rows_readback('\n'.join(self.lines),self.references)
        self.assertEqual(len(result),16)
        self.assertTrue(all(max(r['absolute_errors'])==0 for r in result))
        self.assertEqual(len(expansion_readback('\n'.join(self.expansions))),4)

    def test_missing_duplicate_stale_nonfinite_and_wrong_rows_reject(self):
        cases=[self.lines[:-1],self.lines+[self.lines[0]],
               ['3 1 1 2 -3e-5 1e-5']+self.lines[1:],
               ['1 1 1 nan -3e-5 1e-5']+self.lines[1:],
               ['1 1 1 2 -3e-5 1.1e-5']+self.lines[1:]]
        for lines in cases:
            with self.subTest(lines=lines[:1]),self.assertRaises(ValueError):
                rows_readback('\n'.join(lines),self.references)
        with self.assertRaises(ValueError):rows_readback('\n'.join(self.lines),self.references[:-1])
        stale=[dict(r) for r in self.references];stale[0]['Z']=10.
        with self.assertRaises(ValueError):rows_readback('\n'.join(self.lines),stale)

    def test_inconsistent_normalization_rejects_even_inside_broad_reference_bound(self):
        references=[dict(r) for r in self.references];references[0]['normalized_map_ry']+=1e-14
        lines=[self.lines[0].rsplit(' ',1)[0]+' '+repr(references[0]['normalized_map_ry'])]+self.lines[1:]
        with self.assertRaises(ValueError):rows_readback('\n'.join(lines),references)

    def test_missing_duplicate_nonfinite_and_outside_expansion_bound_reject(self):
        for lines in (self.expansions[:-1],self.expansions+[self.expansions[0]],
                      ['1 1 nan 0 0 1 2 3']+self.expansions[1:],
                      ['1 1 1e-6 0 0 1 2 3']+self.expansions[1:]):
            with self.subTest(lines=lines[:1]),self.assertRaises(ValueError):
                expansion_readback('\n'.join(lines))


if __name__=='__main__':unittest.main()
