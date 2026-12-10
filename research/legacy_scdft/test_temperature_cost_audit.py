import json
from pathlib import Path
import tempfile
import unittest
from temperature_cost_audit import audit,render


class CostTests(unittest.TestCase):
    def test_failed_work_charged_and_unreceipted_staging_not_zero_cost(self):
        with tempfile.TemporaryDirectory() as tmp:
            research=Path(tmp).resolve();raw=research/'raw';raw.mkdir()
            for n,status,wall in ((1,'PASS',2.),(2,'FAIL',3.)):
                root=raw/f'portable-z-sweep-{n:03}';(root/'results/zsweep').mkdir(parents=True)
                command=['native.x'];(root/'run-manifest.json').write_text(json.dumps(dict(command=command,rows=[1,16])))
                receipt=dict(cwd=str(root),command=command,status=status,wall_s=wall,max_individual_descendant_rss_bytes=123)
                (root/'results/zsweep/receipt.json').write_text(json.dumps(receipt))
            (raw/'portable-z-sweep-003').mkdir()
            result=audit(research);group=result['groups'][0]
            self.assertEqual((group['charged_s'],group['pass_s'],group['fail_s']),(5.,2.,3.))
            self.assertEqual(len(group['roots_without_receipt']),1)
            self.assertEqual(json.loads(render(result)),result)
            self.assertFalse(result['scientific_source_closures_requalified'])
            path=raw/'portable-z-sweep-002/results/zsweep/receipt.json';bad=json.loads(path.read_text())
            bad['cwd']='stale-owner';path.write_text(json.dumps(bad))
            with self.assertRaises(ValueError):audit(research)


if __name__=='__main__':unittest.main()
