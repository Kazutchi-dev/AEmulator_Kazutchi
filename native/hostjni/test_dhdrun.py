"""Host regression for the source runner, not an Android guest boot test."""
import os
import pathlib
import subprocess
import tempfile

source = pathlib.Path(__file__).with_name("dhdrun.c")
with tempfile.TemporaryDirectory() as d:
    root = pathlib.Path(d)
    exe = root / "dhdrun"
    subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", str(source), "-o", str(exe)], check=True)
    props = root / "props"
    props.write_bytes(b"test")
    child = root / "child.py"
    child.write_text("""
import os, socket
assert os.environ['DHD_BINDER'] == '/test/binder'
assert os.environ['DHD_GL'] == '/test/gl'
assert os.environ['DHD_INPUT'] == '/test/input'
assert os.environ['DHD_FB_W'] == '540'
assert os.environ['DHD_CREDS'] == '/test/creds'
assert os.environ['TEST_GUEST'] == 'value'
assert os.environ['OTHER_GUEST'] == 'value2'
assert 'DHD_ENV_TEST_GUEST' not in os.environ
assert 'DHD_ENV_OTHER_GUEST' not in os.environ
assert 'DHD_SOCK_test' not in os.environ
assert os.environ['ANDROID_PROPERTY_WORKSPACE'] == '30,4'
assert os.pread(30, 4, 0) == b'test'
s = socket.socket(fileno=int(os.environ['ANDROID_SOCKET_test']))
assert s.getsockname().endswith('/guest.sock')
assert os.getpgrp() == os.getpid()
""")
    env = dict(os.environ, DHD_BINDER="/test/binder", DHD_GL="/test/gl",
               DHD_INPUT="/test/input", DHD_FB_W="540", DHD_CREDS="/test/creds",
               DHD_ENV_TEST_GUEST="value", DHD_ENV_OTHER_GUEST="value2",
               DHD_SOCK_test=str(root / "guest.sock") + ",660")
    import sys
    subprocess.run([str(exe), str(props), "30", sys.executable, str(child)], env=env, check=True)
    print("dhdrun source: environment, property fd, socket and process group passed")
