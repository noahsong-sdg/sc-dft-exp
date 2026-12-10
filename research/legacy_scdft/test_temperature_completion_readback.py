import array
import struct
import unittest
from unittest.mock import patch
import test_temperature_residual_readback as fixture
import temperature_completion_readback as reader


class CompletionReadbackTests(fixture.FullResidualMetricTests):
    def setUp(self):
        super().setUp();self.done=16384
        (self.root/'native.log').write_text('TEMPERATURE_2K_COMPLETION_ACTION_PASS\n')
        self.controls()

    def controls(self):
        indices=[1,8192,16384,16385,41626,66867,1,33970,67940]
        values=[self.saved[i-1] for i in indices[:6]]+[self.saved[self.n+i-1] for i in indices[6:]]
        largest=max(map(abs,values));bound=2e-13+2e-12*largest
        (self.root/'completion-controls.bin').write_bytes(array.array('d',values+values).tobytes())
        (self.root/'completion-controls.meta').write_text(
            'temperature-2K-complete-prefix-controls-v1\n'+'c'*64+'\n'+
            ' '.join(map(str,[self.done,*indices]))+f'\n0 {bound} {largest}\n')

    def invoke(self):
        self.controls()
        with patch.object(reader,'native_arrays',return_value=(self.counts,self.state)), \
             patch.object(reader,'case_readback',return_value=({},self.saved)):
            return reader.readback(self.root,self.geometry,self.completed,self.candidate,'c'*64,'prefix',self.done)

    def test_complete_controls_cannot_be_partial_right_or_stale(self):
        self.controls()
        p=self.root/'completion-controls.bin';original=p.read_bytes()
        for offset in (0,6*8,15*8):
            raw=bytearray(original);struct.pack_into('=d',raw,offset,.02);p.write_bytes(raw)
            with patch.object(reader,'native_arrays',return_value=(self.counts,self.state)), \
                 patch.object(reader,'case_readback',return_value=({},self.saved)):
                with self.assertRaises(ValueError):
                    reader.readback(self.root,self.geometry,self.completed,self.candidate,'c'*64,'prefix',self.done)
        p.write_bytes(original);p=self.root/'completion-controls.meta';p.write_text(p.read_text().replace('c'*64,'d'*64))
        with patch.object(reader,'native_arrays',return_value=(self.counts,self.state)), \
             patch.object(reader,'case_readback',return_value=({},self.saved)):
            with self.assertRaisesRegex(ValueError,'Invalid complete'):
                reader.readback(self.root,self.geometry,self.completed,self.candidate,'c'*64,'prefix',self.done)


if __name__=='__main__':unittest.main()
