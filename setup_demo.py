"""Create a local environment and install the CPU player dependencies."""
from pathlib import Path
import os
import subprocess
import sys
import venv


def main():
    if not (3, 10) <= sys.version_info[:2] <= (3, 12):
        raise SystemExit("Use Python 3.10, 3.11 or 3.12. Python 3.11 is recommended.")
    root = Path(__file__).resolve().parent
    target = root / ".venv"
    if not (target / "pyvenv.cfg").is_file():
        venv.EnvBuilder(with_pip=True).create(target)
    python = target / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run([str(python), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    torch_args = ["torch==2.11.0"]
    if sys.platform != "darwin":
        torch_args += ["--index-url", "https://download.pytorch.org/whl/cpu"]
    subprocess.run([str(python), "-m", "pip", "install", *torch_args], check=True)
    subprocess.run([str(python), "-m", "pip", "install", "-r", str(root / "requirements.txt")], check=True)
    subprocess.run([str(python), str(root / "demo.py"), "--check"], cwd=root, check=True)
    print("Setup finished. Run play.ps1 on Windows or sh play.sh on macOS/Linux.")


if __name__ == "__main__":
    main()
