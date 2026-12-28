import sys
import shutil

print("Python version:", sys.version.split()[0])
print("Python executable:", sys.executable)
print("Git available:", shutil.which("git") is not None)
try:
    import notebook
    print("Jupyter Notebook package: installed")
except ImportError:
    print("Jupyter Notebook package: not detected (optional; install with: python -m pip install jupyter)")
