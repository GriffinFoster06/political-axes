"""Check the simulated politicians' overall (G) scores against their real voting records.

The 135 simulated politicians answer from 11 hand-written templates plus individual
overrides, so their placements are only as good as those templates. This compares the
simulation with something independent: DW-NOMINATE first-dimension scores from Voteview,
estimated from every roll-call vote each member cast. It covers the politicians who
served in Congress since 1997; for each, the most recent Congress is used.

How to read it:
- The overall correlation is mostly party, so the within-party correlations are the real test.
- DW-NOMINATE has known blind spots. Members who vote against their own party from the
  far end (the Squad on some Democratic bills, Rand Paul and Thomas Massie on spending)
  score as more moderate or more extreme than their positions. It also averages a whole
  career, so people who moved (Elise Stefanik) or whose record predates their current
  views look different. Large gaps for these are expected, not errors in the quiz.
- Gaps for anyone else are worth a look at that person's overrides in sim/answers/.

Usage (Voteview data lives on the repo's data branch):
    git fetch origin data
    python3 sim/voteview_check.py            # reads origin/data:raw/voteview/HSall_members.csv.gz
    python3 sim/voteview_check.py PATH.csv.gz
Writes sim/out/voteview_check.txt.
"""
import csv
import gzip
import io
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from roster import R  # noqa: E402

EXPECTED_GAPS = {"aoc", "omar", "tlaib", "pressley", "rpaul", "rpaul_sr", "massie", "stefanik"}


def members(path=None):
    if path:
        raw = Path(path).read_bytes()
    else:
        raw = subprocess.run(["git", "show", "origin/data:raw/voteview/HSall_members.csv.gz"],
                             cwd=HERE.parent, capture_output=True, check=True).stdout
    out = {}
    for r in csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(raw)), encoding="utf-8")):
        if r["chamber"] == "President" or not r["nominate_dim1"] or int(r["congress"]) < 105:
            continue
        last, _, first = r["bioname"].partition(",")
        first = first.strip().split()[0].lower().strip("()") if first.strip() else ""
        out.setdefault((last.strip().lower(), first), []).append(r)
    return out


def match(mem, name):
    parts = name.lower().replace(".", "").split()
    first, last = parts[0], parts[-1]
    cands = [v for (l, f), v in mem.items() if l == last and f and (f.startswith(first[:3]) or first.startswith(f[:3]))]
    if not cands:
        return None
    recs = max(cands, key=lambda v: max(int(x["congress"]) for x in v))
    return max(recs, key=lambda x: int(x["congress"]))


def main():
    mem = members(sys.argv[1] if len(sys.argv) > 1 else None)
    scores = {r["id"]: r for r in csv.DictReader(open(HERE / "out" / "scores.csv"))}
    rows = []
    for p in R:
        rec = match(mem, p["name"])
        g = scores.get(p["id"], {}).get("G")
        if rec is None or g in (None, ""):
            continue
        rows.append((p["id"], p["name"], p["party"], float(g), float(rec["nominate_dim1"]), rec["bioname"], int(rec["congress"])))
    G = np.array([r[3] for r in rows])
    N = np.array([r[4] for r in rows])
    out = [f"Simulated overall (G) vs DW-NOMINATE dimension 1: {len(rows)} politicians who served in Congress since 1997",
           f"all: r = {np.corrcoef(G, N)[0, 1]:.3f}"]
    for party in ("D", "R"):
        sub = [r for r in rows if r[2] == party]
        g = np.array([r[3] for r in sub]); n = np.array([r[4] for r in sub])
        b = np.polyfit(n, g, 1)
        res = g - np.polyval(b, n)
        z = res / res.std()
        out.append(f"{party} ({len(sub)}): within-party r = {np.corrcoef(g, n)[0, 1]:.3f}")
        out.append("  largest gaps (z > 0: quiz places them further right than their votes):")
        for r, zz in sorted(zip(sub, z), key=lambda t: -abs(t[1]))[:8]:
            flag = "known NOMINATE blind spot" if r[0] in EXPECTED_GAPS else "check overrides"
            out.append(f"    {r[1]:<24} quiz {r[3]:+.2f}  votes {r[4]:+.3f}  z {zz:+.1f}  ({r[6]}th Congress; {flag})")
    out.append("")
    out.append("All matches (id, quiz G, DW-NOMINATE, Voteview name, Congress):")
    for r in sorted(rows, key=lambda r: r[4]):
        out.append(f"  {r[0]:<14} {r[3]:+.2f}  {r[4]:+.3f}  {r[5]} ({r[6]})")
    text = "\n".join(out) + "\n"
    (HERE / "out" / "voteview_check.txt").write_text(text)
    print("\n".join(out[:22]))


if __name__ == "__main__":
    main()
