"""Unpack the C++ and Python source printed in the four research notes."""
import argparse
from pathlib import Path
import re

ARCHIVE = Path(__file__).resolve().parent
SOURCES = {
    "Mobius_Factor_Pairing_2026-11-28.md": ("pairing", ["scan.cpp"]),
    "Mobius_Factor_Exchanges_Followup_2026-11-28.md": (
        "exchanges", ["experiment.cpp", "safe.cpp", "odd_quotients.py", "verify_window.py"]
    ),
    "Mobius_Cross_Scale_Cancellation_2026-11-28.md": (
        "scales", ["sieve.cpp", "study.py", "variance.py", "band.cpp", "check.py"]
    ),
    "Lonely_Runner_Mobius_Transfer_Review_2026-11-28.md": ("runner", ["check.py"]),
}


def extract_sources(output):
    pattern = re.compile(r"^```(cpp|python)\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
    for note, (folder, names) in SOURCES.items():
        blocks = pattern.findall((ARCHIVE / note).read_text(encoding="utf-8"))
        if len(names) != len(blocks):
            raise ValueError(f"{note}: expected {len(names)} source blocks, found {len(blocks)}")
        target = output / folder
        target.mkdir(parents=True, exist_ok=True)
        for (language, source), name in zip(blocks, names):
            if language != ("python" if name.endswith(".py") else "cpp"):
                raise ValueError(f"{note}: language mismatch for {name}")
            with (target / name).open("x", encoding="utf-8") as destination:
                destination.write(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory for unpacked sources")
    extract_sources(parser.parse_args().output)
