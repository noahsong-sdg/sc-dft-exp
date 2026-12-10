"""Start a known guard PID and a separate macOS idle-sleep assertion owner."""
import subprocess


def launch(command, cwd):
    guard = subprocess.Popen(command, cwd=cwd)
    try:
        idle = subprocess.Popen(['/usr/bin/caffeinate', '-i', '-w', str(guard.pid)], cwd=cwd)
    except BaseException:
        guard.terminate()
        guard.wait()
        raise
    return guard, idle
