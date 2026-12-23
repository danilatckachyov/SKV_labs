import json
import subprocess
import sys


def run(arg, data=b""):
    return subprocess.run([sys.executable, sys.argv[1], arg], input=data, capture_output=True)


assert json.loads(run("numbers.txt").stdout)["total"] == 12
assert json.loads(run("-", b"2 5").stdout)["mean"] == 3.5
assert run("-", b"1 x").returncode == 2
assert run("no-file-here.txt").returncode == 2
print("Four interface tests passed")
assert run("-", b"inf").returncode == 2
