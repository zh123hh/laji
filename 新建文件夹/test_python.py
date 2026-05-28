import sys
import subprocess

print("Python executable:", sys.executable)
print("\nsys.path:")
for p in sys.path:
    print("  ", p)

print("\nChecking if flask is installed...")
try:
    import flask
    print("flask is installed at:", flask.__file__)
except ImportError:
    print("flask is NOT installed")

print("\nRunning pip list via subprocess...")
result = subprocess.run([sys.executable, "-m", "pip", "list"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)