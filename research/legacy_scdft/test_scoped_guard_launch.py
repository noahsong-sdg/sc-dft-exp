from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from scoped_guard_launch import launch


class ScopedGuardLaunchTest(unittest.TestCase):
    def test_separate_known_guard_and_wait_target(self):
        guard, idle = Mock(pid=123), Mock(pid=456)
        with patch('scoped_guard_launch.subprocess.Popen', side_effect=[guard, idle]) as popen:
            self.assertEqual(launch(['python', 'guard.py'], '/work'), (guard, idle))
        self.assertEqual(popen.call_args_list[0].args, (['python', 'guard.py'],))
        self.assertEqual(popen.call_args_list[1].args, (['/usr/bin/caffeinate', '-i', '-w', '123'],))
        self.assertTrue(all(c.kwargs == dict(cwd='/work') for c in popen.call_args_list))
        guard.terminate.assert_not_called()

    def test_assertion_start_failure_reaps_only_owned_guard(self):
        guard = Mock(pid=123)
        with patch('scoped_guard_launch.subprocess.Popen', side_effect=[guard, OSError('spawn failure')]):
            with self.assertRaises(OSError):
                launch(['python', 'guard.py'], '/work')
        guard.terminate.assert_called_once_with()
        guard.wait.assert_called_once_with()

    @unittest.skipUnless(sys.platform == 'darwin', 'macOS caffeinate process contract')
    def test_real_mac_fork_exec_roles_and_scoped_lifetime(self):
        with tempfile.TemporaryDirectory() as directory:
            finish = Path(directory)/'finish'
            code = 'import pathlib,sys,time\nwhile not pathlib.Path(sys.argv[1]).exists():time.sleep(.01)'
            guard, idle = launch([sys.executable, '-c', code, str(finish)], directory)
            try:
                self.assertNotEqual(guard.pid, idle.pid)
                self.assertIsNone(guard.poll())
                self.assertIsNone(idle.poll())
                command = subprocess.check_output(['/bin/ps', '-p', str(idle.pid), '-o', 'comm='], text=True).strip()
                self.assertEqual(Path(command).name, 'caffeinate')
                args = subprocess.check_output(['/bin/ps', '-p', str(idle.pid), '-o', 'command='], text=True)
                self.assertIn('-i -w '+str(guard.pid), args)
                finish.touch()
                self.assertEqual(guard.wait(timeout=3), 0)
                self.assertEqual(idle.wait(timeout=3), 0)
            finally:
                for process in (guard, idle):
                    if process.poll() is None:
                        process.terminate()
                        process.wait(timeout=3)
