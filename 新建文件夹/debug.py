import sys
import os
import subprocess

print("=== Python Environment Debug ===")
print("\n1. Python executable:", sys.executable)

print("\n2. sys.path:")
for i, p in enumerate(sys.path):
    print(f"   {i}: {p}")

print("\n3. APPDATA:", os.environ.get('APPDATA', 'Not found'))

user_site = os.path.join(os.environ['APPDATA'], 'Python', 'Python313', 'site-packages')
print(f"\n4. Expected user site-packages: {user_site}")
print(f"   Exists: {os.path.exists(user_site)}")

print("\n5. Checking flask installation via pip:")
result = subprocess.run([sys.executable, "-m", "pip", "show", "flask"], 
                        capture_output=True, text=True)
print("   pip show flask output:")
print("   STDOUT:", result.stdout)
print("   STDERR:", result.stderr)

print("\n6. Trying to import flask after adding user site to path:")
sys.path.insert(0, user_site)
print(f"   sys.path[0] = {sys.path[0]}")
try:
    import flask
    print(f"   SUCCESS: flask found at {flask.__file__}")
except ImportError as e:
    print(f"   FAILED: {e}")

print("\n7. Checking what's in user site-packages:")
if os.path.exists(user_site):
    files = os.listdir(user_site)
    print(f"   Found {len(files)} items:")
    for f in sorted(files)[:10]:
        print(f"     {f}")
    if len(files) > 10:
        print(f"     ... and {len(files)-10} more")
else:
    print("   Directory does not exist!")