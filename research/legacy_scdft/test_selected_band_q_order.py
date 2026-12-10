import unittest
from selected_band_q_order import numeric_geometry


class QOrderTests(unittest.TestCase):
    def geometry(self, ids):
        return '\n'.join(['shifted-kernel-geometry-v1','8 26 48 F','cell','rotations',
                          ' '.join(str(i*3+j) for i in ids for j in range(3))])+'\n'

    def test_persisted_lexicographic_columns(self):
        ids=sorted(range(1,27),key=str)
        headers=[f'/inputs/pwscf.elph{i}' for i in ids]
        result=numeric_geometry(self.geometry(ids),headers)
        self.assertEqual(result,self.geometry(range(1,27)))
        self.assertEqual(numeric_geometry(result,[f'pwscf.elph{i}' for i in range(1,27)]),result)

    def test_stale_duplicate_missing_and_ambiguous_ids(self):
        headers=[f'pwscf.elph{i}' for i in range(1,27)]
        for bad in (headers[:-1],headers[:-1]+[headers[0]],headers[:-1]+['pwscf.elph27'],
                    headers[:-1]+['pwscf.elph026']):
            with self.subTest(headers=bad),self.assertRaises(ValueError):
                numeric_geometry(self.geometry(range(1,27)),bad)
        with self.assertRaises(ValueError):
            numeric_geometry(self.geometry(range(1,27)).replace('8 26 48 F','8 26 47 F'),headers)


if __name__=='__main__':unittest.main()
