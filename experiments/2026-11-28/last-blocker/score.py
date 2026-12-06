"""Score the recorded forecasts. Run with Python and redirect stdout to answers.csv."""

import csv
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from lonely_runner import checker

INPUT = HERE.parent / "missing-representations/handoff-test/last-blocker-inputs.csv"
EXPOSED = {"n8-r013", "n9-r003"}
CHECKER_SHA256 = "ba240664c273d254d0ab8d2da053dc1248dd0b0a88cd5f1c4ed35a3f6c579971"
COLUMNS = (
    "case_id", "n_total", "previously_printed_endpoint", "first_time",
    "first_window_end", "first_exit_pairs", "predicted_speed", "predicted_lap",
    "predicted_time", "distances_at_prediction_by_speed", "blocking_speeds", "score",
)


def read_csv(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))


def first_by_exit_scan(speeds, n):
    """Independently crosscheck the answer key by testing every earlier exit."""
    exits = sorted({Fraction(n * k + 1, n * v) for v in speeds for k in range(v)})
    for t in exits:
        p, q = t.as_integer_ratio()
        if all(n * min(v * p % q, -v * p % q) >= q for v in speeds):
            return t
    return None


def score(case, prediction):
    case_id = case["case_id"]
    n = int(case["n_total"])
    d = Fraction(1, n)
    speeds = tuple(map(int, case["moving_speeds"].split()))
    if len(speeds) != n - 1 or len(set(speeds)) != len(speeds) or min(speeds) <= 0:
        raise ValueError(f"Invalid input speeds for {case_id}")
    windows = checker.feasible_intervals(speeds, d)
    if not windows:
        raise ArithmeticError(f"No first endpoint for {case_id}")
    first, end = windows[0]
    if first_by_exit_scan(speeds, n) != first:
        raise ArithmeticError(f"Event scan and first interval disagree for {case_id}")
    exits = [(v, int(v * first - d)) for v in speeds if (v * first - d).denominator == 1]
    if not exits or any(checker.circular_distance(v * first) < d for v in speeds):
        raise ArithmeticError(f"First endpoint check failed for {case_id}")
    result = dict.fromkeys(COLUMNS, "")
    result.update(case_id=case_id, n_total=n, previously_printed_endpoint=int(case_id in EXPOSED),
                  first_time=first, first_window_end=end,
                  first_exit_pairs=" ".join(f"{v}:{k}" for v, k in exits))
    speed, lap = prediction["predicted_speed"], prediction["predicted_lap"]
    if not speed and not lap:
        result["score"] = "abstained"
        return result
    v, k = int(speed), int(lap)
    if v not in speeds or not 0 <= k < v:
        raise ValueError(f"Invalid forecast pair for {case_id}")
    t = (k + d) / v
    distances = {s: checker.circular_distance(s * t) for s in speeds}
    blockers = [s for s, distance in distances.items() if distance < d]
    qualifies = not blockers
    if qualifies != any(left <= t <= right for left, right in windows):
        raise ArithmeticError(f"Distance and interval scores disagree for {case_id}")
    if ((v, k) in exits) != (t == first) or (qualifies and t < first):
        raise ArithmeticError(f"Exit labels and endpoint order disagree for {case_id}")
    category = "invalid"
    if qualifies:
        category = "first" if t == first else "later"
    result.update(predicted_speed=v, predicted_lap=k, predicted_time=t,
                  distances_at_prediction_by_speed=" ".join(f"{s}:{x}" for s, x in distances.items()),
                  blocking_speeds=" ".join(map(str, blockers)), score=category)
    return result


def main():
    if sha256(Path(checker.__file__).read_bytes()).hexdigest() != CHECKER_SHA256:
        raise ValueError("The reference checker differs from the pinned version")
    cases, predictions = read_csv(INPUT), read_csv(HERE / "predictions.csv")
    case_ids = [r["case_id"] for r in cases]
    if len(set(case_ids)) != 27 or len(case_ids) != 27 or not EXPOSED.issubset(case_ids):
        raise ValueError("Expected 27 distinct panel cases including both previously printed IDs")
    if case_ids != [r["case_id"] for r in predictions]:
        raise ValueError("Predictions do not align with the ordered input panel")
    answers = [score(case, prediction) for case, prediction in zip(cases, predictions)]
    writer = csv.DictWriter(sys.stdout, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(answers)


if __name__ == "__main__":
    main()
