"""Treppenlauf 2027 – alle Tests nacheinander.

Aufruf im Ordner 5_tests:   python pruefe_alles.py
"""
import subprocess
import sys
from pathlib import Path

hier = Path(__file__).resolve().parent
offen = 0
for phase in (2, 3, 4, 5):
    offen += subprocess.run([sys.executable, str(hier / f"pruefe_phase{phase}.py")]).returncode
    print()
sys.exit(1 if offen else 0)
