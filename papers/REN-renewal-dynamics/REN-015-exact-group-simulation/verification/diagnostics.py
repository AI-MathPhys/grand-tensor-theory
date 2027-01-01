"""Run the distributional checks and collect summaries of the recorded experiments."""
from pathlib import Path
import subprocess
import sys

COMMANDS = (
    "pilot.py --validate --summary results.csv",
    "sensitivity.py --summary sensitivity.csv",
    "cohorts.py --validate --summary cohorts.csv",
    "path_checks.py",
    "cavity.py --summary cavity.csv",
)


def main():
    out = []
    for command in COMMANDS:
        result = subprocess.run([sys.executable, "-B", *command.split()],
                                cwd=Path(__file__).resolve().parent, check=True,
                                stdout=subprocess.PIPE, text=True)
        out.extend(["$ python -B " + command, result.stdout.rstrip(), ""])
    print("\n".join(line.rstrip() for line in "\n".join(out).splitlines()))


if __name__ == "__main__":
    main()
