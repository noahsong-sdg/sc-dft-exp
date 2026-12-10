import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import temperature_occupation_validation_inputs as owner


class ValidationInputsTests(unittest.TestCase):
    def test_replay_and_all_parent_identifiers_are_required(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);qmp=root/'q.json';qrp=root/'r.json'
            qmp.write_text('{}');qrp.write_text('{}');wp=root/'w.json'
            keys=('candidate_manifest','candidate_result','oracle_manifest','oracle_result','context_sha256','qe_root')
            m={k:k for k in keys};m.update(qualification_manifest=str(qmp),qualification_result=str(qrp),witness_result=str(wp))
            qm=dict(m,phase='qualification');qr=dict(direct_split_bitwise_equal=True)
            observed=dict(candidate_rejected=False,infinity_norm_lower_bound_ry=1e-6)
            sources=(qmp,qrp,Path(owner.__file__).with_name('temperature_residual_witness.py'))
            recorded=dict(observed,inputs=[owner.identity(p) for p in sources])
            wp.write_text(json.dumps(recorded));pins={str(p):owner.identity(p) for p in (*sources,wp)}
            def invoke():
                with patch.object(owner,'accepted',return_value=(qm,qr,{})),patch.object(owner,'evaluate',return_value=observed):
                    return owner.nonrejection(m,pins)
            self.assertEqual(invoke()[1],observed)
            observed['candidate_rejected']=True
            with self.assertRaisesRegex(ValueError,'measured validation non-rejection'):invoke()
            observed['candidate_rejected']=False
            for key in keys:
                old=qm[key];qm[key]='different'
                with self.assertRaisesRegex(ValueError,'accepted validation screen'):invoke()
                qm[key]=old
            recorded['infinity_norm_lower_bound_ry']=0;wp.write_text(json.dumps(recorded));pins[str(wp)]=owner.identity(wp)
            with self.assertRaisesRegex(ValueError,'measured validation non-rejection'):invoke()
            recorded.update(observed);recorded['inputs'][0]['sha256']='stale'
            wp.write_text(json.dumps(recorded));pins[str(wp)]=owner.identity(wp)
            with self.assertRaisesRegex(ValueError,'Stale validation input'):invoke()


if __name__=='__main__':unittest.main()
