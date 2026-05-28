import subprocess
import sys

print("Python:", sys.executable)
print("\n=== Installing flask ===")
result = subprocess.run([sys.executable, "-m", "pip", "install", "--user", "flask"], 
                       capture_output=True, text=True)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)

print("\n=== Checking if flask is installed ===")
result = subprocess.run([sys.executable, "-m", "pip", "list"], 
                       capture_output=True, text=True)
print("Installed packages:")
print(result.stdout[:2000])