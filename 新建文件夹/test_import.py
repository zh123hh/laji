import sys
import subprocess

print("Python executable:", sys.executable)
print("\nsys.path:")
for p in sys.path:
    print("  ", p)

print("\nChecking pip installation path:")
result = subprocess.run([sys.executable, "-m", "pip", "show", "flask"], capture_output=True, text=True)
print("pip show flask:")
print(result.stdout)
print(result.stderr)

print("\nTrying to import flask:")
try:
    import flask
    print(f"SUCCESS: flask imported from {flask.__file__}")
except ImportError as e:
    print(f"FAILED: {e}")

print("\nChecking site-packages directories:")
for p in sys.path:
    if 'site-packages' in p.lower() and os.path.exists(p):
        print(f"\nContents of {p}:")
        try:
            files = os.listdir(p)
            flask_files = [f for f in files if 'flask' in f.lower()]
            if flask_files:
                print("  Flask-related files found:")
                for f in flask_files:
                    print(f"    {f}")
            else:
                print("  No flask files found")
        except:
            print("  Cannot access directory")

import os
site_packages = [p for p in sys.path if 'site-packages' in p.lower() and os.path.exists(p)]
print(f"\nFound {len(site_packages)} site-packages directories")