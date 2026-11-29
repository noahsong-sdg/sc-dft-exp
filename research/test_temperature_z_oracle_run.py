import array
import json
from pathlib import Path
import struct
import tempfile
import unittest

from temperature_z_oracle_run import HEADER,native_samples,readback,run
from temperature_z_run import expected_beta


class TemperatureOracleReadbackTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.g=self.root/'geometry';self.g.mkdir()
        self.full=self.root/'completed';self.full.mkdir();self.oracle=self.root/'oracle';self.oracle.mkdir()
        self.context='a'*64;self.n=67940;size=2*self.n;self.beta=expected_beta(2)
        (self.g/'native-init.meta').write_text('native-init-v1; arrays are native binary64/int32, Fortran order\n'
            '66867 67940 67940 100 512 26 32768\n1 .1 .05 1 1 1 .01\nT\n')
        xi=array.array('d',[1.])*size;xi[2]=xi[self.n+2]=0
        dk=array.array('d',[1.])*size;zero=array.array('d',[0.])*size;indices=array.array('i',[1])*size
        data=bytes(1600)+xi.tobytes()+zero.tobytes()+dk.tobytes()+zero.tobytes()*2+indices.tobytes()*2
        (self.g/'native-init.bin').write_bytes(data)
        values=array.array('d',[0.])*size
        samples=[(1,1,1,1.),(1,2,66867,2.),(1,3,3,3.),(2,1,1,4.),(2,2,67940,5.),(2,3,3,6.)]
        lines=[HEADER]
        for side,number,index,value in samples:
            values[(side-1)*self.n+index-1]=value
            lines.append(f'{side} {number} {index} 1 1 {0 if index==3 else 1} 1')
        payload=values.tobytes()
        (self.full/'z-checkpoint.meta').write_text('ordered-Z-checkpoint-v1; partial sums, not full Z\n'
            +self.context+f'\n66867 67940 67940 66867\n{self.beta:.17g}\n')
        (self.full/'z-checkpoint.bin').write_bytes(payload);(self.full/'full-z.bin').write_bytes(payload)
        (self.full/'full-z.meta').write_text(f'native-Z-v1; binary64 Fortran order\n66867 67940 67940 100 1\n{self.beta:.17g} .1 .05 1 1 1 0 0\nF\n')
        (self.oracle/'z-samples.meta').write_text('\n'.join(lines)+'\n')
        (self.oracle/'z-oracle-samples.bin').write_bytes(struct.pack('<12d',*(list(range(1,7))*2)))
        (self.oracle/'native.log').write_text('TEMPERATURE_2K_Z_SIX_UNCACHED_FULL_SUMS_BITWISE_PASS\n'
            +f'TEMPERATURE_2K_Z_ORACLE_CONTEXT {self.beta:.17g} {self.context}\n')

    def check(self):return readback(self.oracle,self.full,self.g,self.context)

    def corrupt(self,path,data):
        original=path.read_bytes();self.assertNotEqual(data,original);path.write_bytes(data)
        try:
            with self.assertRaises(ValueError):self.check()
        finally:path.write_bytes(original)

    def test_full_sample_values_and_first_fermi_identity_independently_checked(self):
        result=self.check()
        self.assertTrue(result['six_uncached_full_sums_bitwise_equal'])
        self.assertFalse(result['physical_response_verified'])
        samples,_,_=native_samples(self.g)
        self.assertEqual([s[2] for s in samples],[1,66867,3,1,67940,3])
        p=self.oracle/'z-samples.meta'
        self.corrupt(p,p.read_bytes().replace(b'1 3 3 1 1 0 1',b'1 3 4 1 1 0 1'))
        self.corrupt(self.oracle/'z-oracle-samples.bin',struct.pack('<12d',*([0.]*12)))

    def test_stale_temperature_context_incomplete_chain_and_export_reject(self):
        p=self.full/'z-checkpoint.meta';old=p.read_bytes()
        for bad in (old.replace(f'{self.beta:.17g}'.encode(),f'{expected_beta(8.05):.17g}'.encode()),
                    old.replace(self.context.encode(),b'b'*64),old.replace(b'67940 66867',b'67940 66866')):
            self.corrupt(p,bad)
        p=self.full/'full-z.meta';self.corrupt(p,p.read_bytes().replace(b' .1 .05',b' .2 .05'))
        p=self.full/'full-z.bin';self.corrupt(p,bytes(len(p.read_bytes())))
        p=self.oracle/'native.log';self.corrupt(p,p.read_bytes().replace(self.context.encode(),b'b'*64))

    def test_stale_geometry_and_wrong_process_owner_reject_before_build(self):
        p=self.g/'native-init.bin';self.corrupt(p,p.read_bytes()[:-1])
        (self.oracle/'run-manifest.json').write_text(json.dumps(dict(cwd=str(self.oracle),command=['foreign-owner'])))
        with self.assertRaisesRegex(ValueError,'owner'):run(self.oracle)


if __name__=='__main__':unittest.main()
