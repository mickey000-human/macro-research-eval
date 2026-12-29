"""Recompute the synthetic example using Python 3 only."""
import csv
from pathlib import Path

def calculate(group, cutoff):
    with Path(__file__).with_name(group + ".csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    chosen = [max((r for r in rows if r["series"] == s and
                   r["period"] == "2026-" + m and r["released"] <= cutoff),
                  key=lambda r: r["released"])
              for s in ("N", "P") for m in ("03", "04")]
    a, b, c, d = (float(r["value"]) for r in chosen)
    rates = [round(100*(x-1), 2) for x in (b/a, d/c, (b/a)/(d/c))]
    ids = [r["id"] for r in chosen]
    print(group, cutoff, ids, "N%, P%, real%", rates)
    return ids, rates

if __name__ == "__main__":
    for group in "AB":
        assert calculate(group, "2026-05-15 18:00") == (
            ["R6","R5","R3","R8"], [0.40,0.70,-0.30])
    assert calculate("B", "2026-05-18 18:00") == (
        ["R6","R4","R3","R8"], [0.99,0.70,0.29])
