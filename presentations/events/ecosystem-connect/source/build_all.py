"""Rebuild every Ecosystem Connect deliverable. Windows with desktop PowerPoint and Microsoft Edge.

    pip install python-pptx pillow
    python build_all.py

Steps: build_deck.py -> build_leavebehind.py -> export_deck.ps1 (PowerPoint: PDF + PNG renders) -> qa_checks.py
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(*cmd):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=HERE)


run(sys.executable, "build_deck.py")
run(sys.executable, "build_leavebehind.py")
run("powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "export_deck.ps1")
run(sys.executable, "qa_checks.py")
