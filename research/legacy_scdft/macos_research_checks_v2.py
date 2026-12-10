"""Run frozen research fixtures with fresh executable inodes on macOS."""
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

COPY2=shutil.copy2


def fixture_copy(source,destination,*,follow_symlinks=True):
    destination=Path(destination)
    if destination.name!='verify-gap-seed.x' or not destination.is_file():
        return COPY2(source,destination,follow_symlinks=follow_symlinks)
    # The old private fixture executable has already run. Replacing its contents
    # in place can retain macOS signature state for that inode. Keep the old
    # file until a complete new inode is ready; never retry a killed process.
    fd,name=tempfile.mkstemp(prefix='.fresh-fixture-',dir=destination.parent)
    os.close(fd)
    try:
        COPY2(source,name,follow_symlinks=follow_symlinks)
        os.replace(name,destination)
    finally:
        Path(name).unlink(missing_ok=True)
    return str(destination)


def main():
    root=Path(__file__).resolve().parent
    suite=unittest.defaultTestLoader.discover(str(root),pattern='test_*.py')
    if sys.platform!='darwin':
        return unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
    import test_full_step_segment_analysis as frozen
    original=frozen.FullStepSegmentAnalysisTest.prepare
    def prepare(self,base):
        with patch.object(frozen.shutil,'copy2',side_effect=fixture_copy):
            return original(self,base)
    with patch.object(frozen.FullStepSegmentAnalysisTest,'prepare',prepare):
        return unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()


if __name__=='__main__':raise SystemExit(0 if main() else 1)
