import subprocess
import sys
from pathlib import Path


def test_it_exits_with_error_for_missing_username() -> None:
    cli = Path(__file__).resolve().parents[1] / "cli.py"

    result = subprocess.run([sys.executable, str(cli)], check=False, capture_output=True, text=True)

    assert result.returncode == 1
    assert "No such argument: username" in result.stdout
