import array
from pathlib import Path
import tempfile
import unittest
from fine_band7_readback import HEADER,metadata,slices


class Band7ReadbackTests(unittest.TestCase):
    def lines(self):
        return [HEADER,'100 32768 512 2 7','1e-12 122.0',*(f'{i-50}.0 0.01' for i in range(100))]

    def test_original_metadata_and_stale_or_nonfinite_context(self):
        self.assertEqual(len(metadata(self.lines())[1]),100)
        for index,value in ((0,'old'),(1,'53 32768 512 2 7'),(2,'0 122'),(4,'-50.0 0.01'),(5,'nan 0.01'),(5,'-48 -1')):
            lines=self.lines();lines[index]=value
            with self.assertRaises(ValueError):metadata(lines)
        with self.assertRaises(ValueError):metadata(self.lines()[:-1])

    def test_streams_signed_rows_and_rejects_trailing_truncated_nonfinite_payload(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'fine.bin';values=array.array('d',[1.,-2.,3.,4.,-5.,6.]);path.write_bytes(values.tobytes())
            self.assertEqual([list(x) for x in slices(path,2,3)],[[1.,-2.,3.],[4.,-5.,6.]])
            for payload in (values.tobytes()[:-1],values.tobytes()+b'X',array.array('d',[1,2,3,4,5,float('nan')]).tobytes()):
                path.write_bytes(payload)
                with self.assertRaises(ValueError):list(slices(path,2,3))


if __name__=='__main__':unittest.main()
