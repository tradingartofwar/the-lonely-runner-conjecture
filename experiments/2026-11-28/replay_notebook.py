"""Replay one research notebook in cell order, checking its saved standard output."""

import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from difflib import unified_diff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path)
    path = parser.parse_args().notebook
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    notebook = json.loads(path.read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    count = 0
    for index, cell in enumerate(notebook["cells"], start=1):
        if cell["cell_type"] != "code":
            continue
        expected = ""
        for output in cell["outputs"]:
            if output["output_type"] != "stream" or output["name"] != "stdout":
                raise ValueError(f"Unexpected output type in cell {index}")
            expected += "".join(output["text"])
        buffer = StringIO()
        with redirect_stdout(buffer):
            exec(compile("".join(cell["source"]), f"{path.name} cell {index}", "exec"), namespace)
        actual = buffer.getvalue()
        if actual != expected:
            difference = unified_diff(expected.splitlines(), actual.splitlines(),
                                      fromfile="saved", tofile="replayed", lineterm="")
            raise SystemExit(f"Mismatch in cell {index}\n" + "\n".join(difference))
        count += 1
    print(f"{path.name}: all {count} code cells matched")


if __name__ == "__main__":
    main()
