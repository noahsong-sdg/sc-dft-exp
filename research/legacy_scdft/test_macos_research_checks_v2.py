from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from macos_research_checks_v2 import fixture_copy


class FixtureReplacementTests(unittest.TestCase):
    def test_replaces_existing_executable_inode_preserving_source(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);source=root/'source';target=root/'verify-gap-seed.x'
            source.write_bytes(b'new executable');source.chmod(0o755)
            target.write_bytes(b'old executed binary');old_inode=target.stat().st_ino
            fixture_copy(source,target)
            self.assertNotEqual(target.stat().st_ino,old_inode)
            self.assertEqual(target.read_bytes(),source.read_bytes())
            self.assertEqual(target.stat().st_mode&0o777,0o755)
            self.assertEqual(list(root.glob('.fresh-fixture-*')),[])

    def test_failed_copy_retains_original_and_removes_temporary(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);target=root/'verify-gap-seed.x';target.write_bytes(b'original')
            old_inode=target.stat().st_ino
            with patch('macos_research_checks_v2.COPY2',side_effect=OSError('copy failed')):
                with self.assertRaises(OSError):fixture_copy(root/'missing',target)
            self.assertEqual(target.read_bytes(),b'original')
            self.assertEqual(target.stat().st_ino,old_inode)
            self.assertEqual(list(root.glob('.fresh-fixture-*')),[])


if __name__=='__main__':unittest.main()
