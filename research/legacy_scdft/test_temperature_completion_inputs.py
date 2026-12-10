"""The specific stopped prefix is distinct from an ordinary failed/crashed run."""
import array
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import temperature_completion_inputs as owner
from inverse_material_run import identity
from temperature_z_run import expected_beta


class InterruptionInputsTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve();self.root=self.base/'stopped';self.root.mkdir()
        self.context='c'*64;self.fm=dict(cwd=str(self.root),phase='full',temperature_kelvin=2,
            context_sha256=self.context,command=['python','old-owner'],guard_source_sha256='a'*64,
            guard_seconds=1200,group_rss_cap_bytes=3221225472,files=[])
        for key in ('candidate_manifest','candidate_result','oracle_manifest','oracle_result',
                    'qualification_manifest','qualification_result','qe_root'):self.fm[key]=key
        self.fullpath=self.base/'full.json';self.fullpath.write_text(json.dumps(self.fm))
        (self.root/'run-manifest.json').write_bytes(self.fullpath.read_bytes())
        receipt=dict(status='FAIL',exit=-15,error='RuntimeError: Native command exit -15',cwd=str(self.root),
            command=self.fm['command'],guard_source_sha256='a'*64,continuous_deadline_s=1200,wall_s=307.,
            max_individual_descendant_rss_bytes=1024,sampled_peak_group_rss_bytes=2048)
        (self.root/'results/residual').mkdir(parents=True)
        (self.root/'results/residual/receipt.json').write_text(json.dumps(receipt))
        (self.root/'campaign_launch_watch.json').write_text('{"phase":"failed"}')
        (self.root/'EARLY_STOP_REASON.json').write_text(json.dumps(dict(threshold_Ry=1e-10,residual_witness_Ry=-1e-5,
            reason='Accepted pilot uncached full-left row rejects candidate; remaining rows cannot restore threshold compliance')))
        for done in (8192,16384):
            folder=self.root/f'full/checkpoint-{done:06d}';folder.mkdir(parents=True)
            (folder/'linear-image-checkpoint.meta').write_text(
                f'ordered-linear-image-checkpoint-v1; unnormalized partial sums\n{self.context}\n66867 67940 67940 1 {done}\n{expected_beta(2)}\n')
            (folder/'linear-image-checkpoint.bin').write_bytes((array.array('d',[0.])*135880).tobytes())
        self.seed=self.root/'full/checkpoint-016384';self.pilot=self.base/'pilot'
        (self.pilot/'direct/checkpoint-000128').mkdir(parents=True)
        (self.pilot/'direct/checkpoint-000128/linear-image-checkpoint.bin').write_bytes(bytes(128*8))
        self.qm=dict(cwd=str(self.pilot),phase='qualification',context_sha256=self.context)
        self.qr=dict(direct_split_bitwise_equal=True)
        self.stop=dict(candidate_rejected=True,stopped_full_run=dict(receipt=receipt,
            classification='deliberate scientific early rejection; incomplete action',
            artifacts=[identity(p) for p in self.root.rglob('*') if p.is_file()]))
        self.stopfile=self.base/'stop.json';self.save_stop()
        self.m={**self.fm, 'interrupted_manifest':str(self.fullpath),'stop_result':str(self.stopfile),
                'prefix_rows':16384,'prefix_checkpoint':str(self.seed)}

    def save_stop(self):self.stopfile.write_text(json.dumps(self.stop))

    def invoke(self):
        with patch.object(owner,'accepted',return_value=(self.qm,self.qr,{})):
            return owner.interruption(self.m)

    def test_specific_scientific_stop_can_supply_unqualified_prefix(self):
        fm,pins=self.invoke();self.assertEqual(fm,self.fm)
        self.assertEqual(pins[str(self.seed/'linear-image-checkpoint.bin')],identity(self.seed/'linear-image-checkpoint.bin'))

    def test_crash_or_unbounded_receipt_not_admitted(self):
        for key,value in (('exit',-11),('status','PASS'),('wall_s',1201),('command',['other'])):
            with self.subTest(key=key):
                old=self.stop['stopped_full_run']['receipt'][key]
                self.stop['stopped_full_run']['receipt'][key]=value;self.save_stop()
                with self.assertRaises(ValueError):self.invoke()
                self.stop['stopped_full_run']['receipt'][key]=old;self.save_stop()

    def test_changed_payload_or_extra_unrecorded_file_rejected(self):
        p=self.seed/'linear-image-checkpoint.bin';original=p.read_bytes();p.write_bytes(b'corrupt')
        with self.assertRaisesRegex(ValueError,'Changed interrupted'):self.invoke()
        p.write_bytes(original);(self.root/'unexpected').touch()
        with self.assertRaisesRegex(ValueError,'Changed interrupted'):self.invoke()

    def test_rehashed_stale_context_or_future_left_data_rejected(self):
        p=self.seed/'linear-image-checkpoint.meta';p.write_text(p.read_text().replace(self.context,'d'*64))
        self.stop['stopped_full_run']['artifacts']=[identity(x) for x in self.root.rglob('*') if x.is_file()];self.save_stop()
        with self.assertRaisesRegex(ValueError,'Stale nonlinear'):self.invoke()

    def test_different_pilot_or_prefix_rejected(self):
        self.qm['context_sha256']='d'*64
        with self.assertRaisesRegex(ValueError,'Different accepted'):self.invoke()
        self.qm['context_sha256']=self.context;self.m['prefix_rows']=8192
        with self.assertRaises(ValueError):self.invoke()


if __name__=='__main__':unittest.main()
