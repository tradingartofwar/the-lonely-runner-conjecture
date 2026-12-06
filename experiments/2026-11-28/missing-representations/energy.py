"""Replay the signed subset-sum certificate using exact integer arithmetic."""
from fractions import Fraction
from itertools import islice
import json
from pathlib import Path


def polynomial(speeds, power):
    coefficients = [1]
    for speed in speeds:
        for _ in range(power):
            result = coefficients + [0] * speed
            for index, value in enumerate(coefficients):
                result[index + speed] -= value
            coefficients = result
    return coefficients


def remove_factor(coefficients, speed):
    """Divide exactly by 1-z^speed via the coefficient recurrence."""
    quotient = coefficients[:-speed]
    for index in range(speed, len(quotient)):
        quotient[index] += quotient[index - speed]
    return quotient


def energy_ratio(speeds, power):
    full = polynomial(speeds, power)
    energy = sum(value * value for value in full)
    total = 0
    for speed in speeds:
        reduced = full
        for _ in range(power):
            reduced = remove_factor(reduced, speed)
        total += sum(value * value for value in reduced)
    return Fraction(energy, total)


def cutoff_passes(ratio, n, power):
    return ratio.numerator * (7*n)**(2*power) >= ratio.denominator * 44**(2*power)


def physical_witness(speeds, n):
    """Check threshold-entry endpoints by direct physical distances."""
    for v in speeds:
        denominator = n * v
        for lap in range(v):
            numerator = n * lap + 1
            if all(v <= w * numerator % denominator <= denominator - v for w in speeds):
                return Fraction(numerator, denominator)
    return None


def evaluate(rows, n):
    summary = {"n": n, "lineups": 0, "physical_hits": 0, "r1_hits": 0, "r2_hits": 0,
               "both_hit": 0, "both_abstain": 0, "first_double_abstention": None}
    for idx, speeds in enumerate(rows):
        summary["lineups"] += 1
        ratios = [energy_ratio(speeds, r) for r in (1, 2)]
        hits = [cutoff_passes(x, n, r) for r, x in enumerate(ratios, 1)]
        summary["r1_hits"] += hits[0]
        summary["r2_hits"] += hits[1]
        summary["both_hit"] += all(hits)
        summary["both_abstain"] += not any(hits)
        witness = physical_witness(speeds, n)
        if any(hits) and witness is None:
            raise ArithmeticError(("energy certificate contradicted", n, speeds))
        summary["physical_hits"] += witness is not None
        if not any(hits) and summary["first_double_abstention"] is None:
            summary["first_double_abstention"] = {
                "row_zero_based": idx, "speeds": list(speeds),
                "energy_ratios": [str(x) for x in ratios],
                "physical_witness": str(witness) if witness is not None else None,
            }
    return summary


def main():
    from roles import skew_rows
    calibration = []
    for speeds in ((2, 8, 9, 17, 18, 19, 20, 21), (3, 39, 53, 69, 420, 4620), tuple(range(1, 9))):
        ratios = [energy_ratio(speeds, r) for r in (1, 2)]
        calibration.append({"speeds": list(speeds), "energy_ratios": [str(x) for x in ratios],
                            "passes": [cutoff_passes(x, len(speeds)+1, r)
                                       for r, x in enumerate(ratios, 1)]})
    cohorts = [evaluate(islice(skew_rows(n), 32), n) for n in (7, 10, 16, 22)]
    result = {"calibration": calibration, "cohorts": cohorts}
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_name("energy-results.json").write_text(output, encoding="utf-8")
    for row in cohorts:
        print(row["n"], row["lineups"], row["r1_hits"], row["r2_hits"], row["both_abstain"],
              row["physical_hits"])


if __name__ == "__main__":
    main()
