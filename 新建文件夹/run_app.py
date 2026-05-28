import subprocess
import sys

print("Starting the garbage classification app...")
result = subprocess.run([sys.executable, "app.py"], capture_output=True, text=True)
print("Return code:", result.returncode)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
