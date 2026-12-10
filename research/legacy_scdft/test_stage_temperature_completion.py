import json
from pathlib import Path
import unittest
from unittest.mock import patch
from stage_temperature_completion import stage


class CompletionSourceAdmissionTests(unittest.TestCase):
    def test_incomplete_wrong_or_failed_ci_cannot_create_runtime_root(self):
        for head,status,conclusion in (('wrong','completed','success'),('source','in_progress',''),('source','completed','failure')):
            with self.subTest(head=head,status=status,conclusion=conclusion):
                observed=json.dumps(dict(headSha=head,status=status,conclusion=conclusion,url='ci'))
                with patch('stage_temperature_completion.subprocess.check_output',return_value=observed), \
                     patch.object(Path,'mkdir') as create:
                    with self.assertRaisesRegex(ValueError,'source CI not passed'):stage('source',1)
                    create.assert_not_called()


if __name__=='__main__':unittest.main()
