"""Independent persisted action controls, including changed previously computed rows."""
import struct
import unittest

import test_temperature_residual_apply as fixture
from temperature_residual_readback import case_readback


class ResidualReadbackTests(fixture.ResidualApplyTests):
    def test_serialized_direct_and_resumed_actions_read_back(self):
        counts=[131,137,137,1]
        done,head=self.execute(counts[:2],1,64);self.assertEqual(done.returncode,0,done.stderr)
        report,_=case_readback(head,[1,64],'-','a'*64,counts)
        self.assertLessEqual(report['uncached_error'],report['uncached_bound'])
        previous=str(head/'checkpoint-000064')
        done,tail=self.execute(counts[:2],65,128,previous);self.assertEqual(done.returncode,0,done.stderr)
        report,_=case_readback(tail,[65,128],previous,'a'*64,counts)
        self.assertTrue(report['completed_left_bytes_preserved'])

    def test_changed_completed_row_uncomputed_padding_and_controls_reject(self):
        counts=[131,137,137,1]
        done,head=self.execute(counts[:2],1,64);self.assertEqual(done.returncode,0,done.stderr)
        previous=str(head/'checkpoint-000064')
        done,tail=self.execute(counts[:2],65,128,previous);self.assertEqual(done.returncode,0,done.stderr)
        path=tail/'checkpoint-000128/linear-image-checkpoint.bin';original=path.read_bytes()
        for offset in (0,128*8):
            bad=bytearray(original);struct.pack_into('<d',bad,offset,123.)
            path.write_bytes(bad)
            with self.assertRaises(ValueError):case_readback(tail,[65,128],previous,'a'*64,counts)
        path.write_bytes(original)
        path=tail/'residual-controls.bin';original=path.read_bytes()
        path.write_bytes(struct.pack('<d',123.)+original[8:])
        with self.assertRaises(ValueError):case_readback(tail,[65,128],previous,'a'*64,counts)

    def test_stale_metadata_temperature_context_and_missing_internal_checkpoint_reject(self):
        counts=[8259,5,8259,1]
        done,root=self.execute(counts[:2],1,8259);self.assertEqual(done.returncode,0,done.stderr)
        case_readback(root,[1,8259],'-','a'*64,counts)
        path=root/'checkpoint-008192/linear-image-checkpoint.meta';original=path.read_text()
        for replacement in (original.replace('a'*64,'b'*64),original+'extra\n'):
            path.write_text(replacement)
            with self.assertRaises(ValueError):case_readback(root,[1,8259],'-','a'*64,counts)
        path.write_text(original);path.unlink()
        with self.assertRaises(FileNotFoundError):case_readback(root,[1,8259],'-','a'*64,counts)


if __name__=='__main__':unittest.main()


class FullResidualMetricTests(unittest.TestCase):
    """Distinguish complete action execution from a passing numerical residual."""
    def setUp(self):
        import array
        import math
        import tempfile
        from pathlib import Path
        from temperature_z_run import expected_beta
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.counts=[66867,67940,67940,100,1,1,1];self.n=67940
        self.geometry=self.root/'geometry';self.completed=self.root/'z';self.candidate=self.root/'candidate'
        for folder in (self.geometry,self.completed,self.candidate):folder.mkdir()
        self.beta=expected_beta(2);gap=array.array('d',[1e-4])*(2*self.n)
        gap[66867:self.n]=array.array('d',[0.])*(self.n-66867)
        dk=array.array('d',[1.])*(2*self.n);dk[66867:self.n]=array.array('d',[0.])*(self.n-66867)
        self.state=dict(xi=array.array('d',[0.])*(2*self.n),dk=dk)
        self.saved=[-3*d for d in gap]
        meta=['temperature-2K-nonlinear-candidate-v1; FULL native residual required',
              '66867 67940 67940 100 1 2',str(self.beta),'a'*64,'fixture','fixture','fixture']
        (self.candidate/'temperature-candidate.meta').write_text('\n'.join(meta)+'\n')
        payload=array.array('d',[1.,2.]);payload.extend(gap);payload.extend(gap)
        (self.candidate/'temperature-candidate.bin').write_bytes(payload.tobytes())
        weights=array.array('d',(.5*math.tanh(self.beta*d/2) if d else 0 for d in gap))
        (self.root/'nonlinear-weights.bin').write_bytes(weights.tobytes())
        (self.completed/'full-z.meta').write_text(
            f'native-Z-v1; binary64 Fortran order\n66867 67940 67940 100 1\n{self.beta}\n F\n')
        (self.completed/'full-z.bin').write_bytes((array.array('d',[2.])*(2*self.n)).tobytes())
        (self.root/'native.log').write_text('TEMPERATURE_2K_NATIVE_RESIDUAL_ACTION_PASS\n')

    def invoke(self):
        from unittest.mock import patch
        import temperature_residual_readback as reader
        with patch.object(reader,'native_arrays',return_value=(self.counts,self.state)), \
             patch.object(reader,'case_readback',return_value=({},self.saved)):
            return reader.readback(self.root,self.geometry,self.completed,self.candidate,'c'*64,'full')

    def test_full_computation_and_numerical_pass_are_distinct(self):
        result=self.invoke();self.assertTrue(result['full_native_residual_verified'])
        self.assertFalse(result['full_space_conditioning_verified']);self.assertFalse(result['physical_response_verified'])
        self.saved[0]+=1e-8;result=self.invoke()
        self.assertTrue(result['full_native_action_computed']);self.assertFalse(result['full_native_residual_verified'])
        self.assertGreater(result['residual']['infinity_ry'],1e-10)

    def test_wrong_nonlinear_weights_reject_even_with_zero_residual(self):
        path=self.root/'nonlinear-weights.bin';raw=path.read_bytes();path.write_bytes(struct.pack('<d',.1)+raw[8:])
        with self.assertRaisesRegex(ValueError,'Independent nonlinear occupation mismatch'):self.invoke()

    def test_old_temperature_z_rejects(self):
        path=self.completed/'full-z.meta';path.write_text(path.read_text().replace(str(self.beta),'19613.355577892344'))
        with self.assertRaisesRegex(ValueError,'Stale full2K Z'):self.invoke()
