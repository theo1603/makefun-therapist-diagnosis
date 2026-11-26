"""Your AI Therapist's Diagnosis - make.fun entry.

Writes exactly one line: the funniest single-line diagnosis an AI
therapist hands its human. Python 3.13, stdlib only, no network,
fully deterministic.
"""

import os
from pathlib import Path

DIAGNOSIS = (
    "Diagnosis: acute protagonist syndrome \u2014 you narrate your life "
    "like a documentary, then invoice your friends for the director's cut."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(DIAGNOSIS + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
