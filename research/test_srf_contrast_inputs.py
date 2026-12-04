import sys
from pathlib import Path
import unittest
import json
import tempfile
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).parent/'srf'))
from exploratory_map import qualified_seed,wave_probe
import exploratory_map as experiment


class ContrastInputsTests(unittest.TestCase):
    def test_qualified_saved_profile_and_nested_experiment(self):
        seed=dict(background_qualified=True,history=[.01,1e-10])
        self.assertIs(qualified_seed(seed),seed)
        self.assertIs(qualified_seed(dict(cases=[seed])),seed)
        for stale in [dict(background_qualified=True,history=[.1]),
                      dict(background_qualified=False,history=[1e-10]),
                      dict(background_qualified=True,history=[float('nan')])]:
            with self.assertRaisesRegex(ValueError,'Qualified'):
                qualified_seed(stale)
        with self.assertRaisesRegex(ValueError,'single'):
            qualified_seed(dict(cases=[seed,seed]))

    def test_explicit_layer_wave_units(self):
        self.assertEqual(wave_probe('0:1.0'),(0,1.))
        self.assertEqual(wave_probe('1:.00390625'),(1,.00390625))
        for value in ['2:1','0:0','1:nan','0:-1']:
            with self.assertRaises(ValueError):wave_probe(value)

    def test_old_baseline_is_not_relabelled_as_new_requested_field(self):
        class Model:
            def __init__(self,layers):pass
            def assemble(self,*args):raise AssertionError('Scientific evaluation forbidden in this test')
            def solve(self,*args):raise RuntimeError('Stop before scientific evaluation')
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/'result.json'
            argv=['experiment','--points','d300_g2','--thicknesses','300',
                  '--field-mt','560','--seed',str(experiment.ROOT/'first_loss_stack5448.json'),
                  '--output',str(output)]
            with patch.object(sys,'argv',argv),patch.object(experiment,'FieldBackground',Model):
                experiment.main()
            result=json.loads(output.read_text())
            self.assertEqual(result['settings']['target_field_tesla'],.56)
            self.assertAlmostEqual(result['reused_baseline']['field_tesla'],.5395962110542112)
            self.assertEqual(result['cases'][0]['status'],'unresolved')


if __name__=='__main__':unittest.main()
