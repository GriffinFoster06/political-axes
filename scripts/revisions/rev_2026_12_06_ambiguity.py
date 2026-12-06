"""Ambiguity pass, December 2026: make every question and answer mean one thing.

The wording edits live beside each topic's answer statements, in
scripts/revisions/statements/Dxx.py (entries whose "why" starts with "Ambiguity pass"),
and are applied to the drafts by rev_2026_10_15_clarity.py. As in the October clarity
pass, no edit adds, removes or reorders options, so answer codes, keys and the
simulated answers keep their positions. The patterns fixed:

- Ranges with gaps ("about $15" next to "about $10 to $12"): ranges now cover every value.
- Size words with no size ("somewhat", "much", "a lot"): defined, in the scope or as
  dotted-term definitions.
- Examples used as definitions ("fewer rules, such as ending background checks"):
  the option now states the rule itself.
- Two choices in one answer (rent caps plus exempting new buildings; police cuts plus
  where the money goes): one choice per ladder; the other goes to scope or to the
  question that already asks it.
- Stems that ask a different question from their options ("should cities be allowed"
  answered with the caps themselves).
- Reasons bundled into answers ("No; they bring jobs").
- "A mix" answers that overlap every other answer: now "about equally".
- Context that went out of date after the 2026 Supreme Court term and 2025 laws.

This script makes the scoring and label changes that go with it:

- abortion_who_decides no longer counts toward overall left-right: wanting one national
  law is the answer of both a national-ban supporter and a national-protection
  supporter. It still counts on federalism.
- The presidential-power axis also scores the filibuster, court size, accepting election
  results and political violence, which aren't about presidents. It is renamed
  "Checks on power", with poles "Checks and balances" and "Fewer checks".
- Trust in government and trust in experts both had the poles "Trusting / Distrusting";
  the poles now say what is trusted.

Run after the October scripts:
    python3 scripts/revisions/statements/run_all.py
    python3 scripts/revisions/rev_2026_10_15_clarity.py
    python3 scripts/revisions/rev_2026_12_06_ambiguity.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AXES = ROOT / "items" / "modules" / "axes.json"
KEYS = ROOT / "items" / "keying.txt"

AXIS_EDITS = {
    "NORMS": {
        "name": "Checks on power",
        "minus": "Checks and balances",
        "plus": "Fewer checks",
        "about": "How far power should be limited by courts, Congress, Senate rules and election results, especially a president's power.",
        "bands": [
            "Strong checks: courts, Congress and institutional rules should limit any president or majority, whoever is in power.",
            "Lean toward checks, with room for leaders to act in real emergencies.",
            "Balance checks against letting leaders and majorities act.",
            "Leaders and majorities should have more room to act without being blocked by courts, rules or Congress.",
            "Few checks: leaders should act decisively, even past traditional limits.",
        ],
    },
    "TRUST": {"minus": "Trusts government", "plus": "Distrusts government"},
    "ESTAB": {"minus": "Trusts experts and media", "plus": "Distrusts experts and media"},
}

KEY_EDITS = {
    # id: (old line, new line)
    "abortion_who_decides": ("abortion_who_decides + FED+", "abortion_who_decides 0 FED+"),
}

# Facts behind context lines added or changed in this pass, checked 2026-12-06.
# "replace" drops the item's older fact records first.
FACTS = {
    "min_wage_jobs": [("Federal minimum wage is $7.25 an hour, unchanged since July 2009", "US Department of Labor, via FRED series STTMINWGFG (2026: 7.25)")],
    "mortgage_deduction": [("Mortgage interest deduction limited to $750,000 of acquisition debt; limit made permanent", "P.L. 119-21 (2025), IRC sec. 163(h)")],
    "nuclear_power": [("94 operating commercial reactors as of March 2026; nuclear about 17% of US generation in 2025", "US Energy Information Administration, Nuclear explained and FAQ 207")],
    "tariff_authority": [("IEEPA does not authorize presidential tariffs; Sections 232, 301 and 122 tariffs unaffected", "Learning Resources, Inc. v. Trump, 607 U.S. ___ (Feb. 20, 2026)")],
    "birthright_citizenship": [("Executive order limiting birthright citizenship struck down 6-3 under the 14th Amendment", "Supreme Court, June 30, 2026 (opinion by Roberts, C.J.)")],
    "english_official": [("Executive Order 14224 designated English the official language; first such designation, not by statute", "EO 14224, 90 FR 11363 (Mar. 6, 2025)")],
    "refugee_cap": [("Refugee ceilings: 7,500 initially for FY2026 (raised to 17,500 in May 2026), 17,500 for FY2027, 231,700 in FY1980", "Presidential Determinations 2025-13, 2026-14, 2026-24; CRS IF13277")],
    "independent_agencies": [("Humphrey's Executor overruled; president may remove FTC commissioners at will; Federal Reserve treated separately (Trump v. Cook)", "Trump v. Slaughter, No. 25-332 (June 29, 2026)")],
    "emergency_duration": [("National emergencies end on their anniversary unless the president publishes a continuation notice; Congress can end one by joint resolution, subject to veto", "50 U.S.C. 1622(a), (d)")],
    "mail_ballot_deadline": [("Federal Election Day statutes do not bar states from counting ballots postmarked by Election Day and received later", "Watson v. Republican National Committee, No. 24-1260 (June 29, 2026)")],
    "public_broadcasting": [("Rescissions Act of 2025 canceled about $1.1 billion for the Corporation for Public Broadcasting for FY2026-2027", "H.R. 4, Rescissions Act of 2025 (July 2025)")],
    "tips_overtime_tax": [("Deductions for tips (up to $25,000) and overtime premium pay (up to $12,500 single) for 2025-2028, phasing out above $150,000 MAGI single", "P.L. 119-21; IRS Publication 6133")],
    "education_department": [("Since 2025 programs moved to Labor, Justice, HHS, Treasury and others by interagency agreement; Congress has not abolished the department", "Education Week program tracker (June 16, 2026); Brookings")],
    "foreign_aid_level": [("USAID ceased operations July 1, 2025, remaining programs moved to State; Rescissions Act of 2025 canceled about $8 billion in foreign aid", "State Department; H.R. 4, Rescissions Act of 2025")],
}
REPLACE_FACTS = {"refugee_cap", "emergency_duration", "education_department"}


def main():
    axes = json.loads(AXES.read_text())
    seen = set()
    for fam in axes["families"]:
        for a in fam["axes"]:
            if a["id"] in AXIS_EDITS:
                a.update(AXIS_EDITS[a["id"]])
                seen.add(a["id"])
    assert seen == set(AXIS_EDITS), set(AXIS_EDITS) - seen
    AXES.write_text(json.dumps(axes, indent=1, ensure_ascii=False) + "\n")

    done = set()
    for p in sorted((ROOT / "items" / "drafts").glob("*.json")):
        data = json.loads(p.read_text())
        changed = False
        for it in data["items"]:
            if it["id"] not in FACTS:
                continue
            old = [] if it["id"] in REPLACE_FACTS else list(it.get("facts") or [])
            claims = {f["claim"] for f in old}
            for claim, source in FACTS[it["id"]]:
                if claim not in claims:
                    old.append({"claim": claim, "source": source, "checked": "2026-12-06", "verify": False})
            if old != it.get("facts"):
                it["facts"] = old
                changed = True
            done.add(it["id"])
        if changed:
            p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    assert done == set(FACTS), set(FACTS) - done

    lines = KEYS.read_text().splitlines()
    for iid, (old, new) in KEY_EDITS.items():
        hits = [i for i, l in enumerate(lines) if l.split("#")[0].strip() in (old, new)]
        assert len(hits) == 1, (iid, hits)
        lines[hits[0]] = new + "  # ambiguity pass: one national law is wanted by both sides"
    KEYS.write_text("\n".join(lines) + "\n")
    print(f"updated {len(seen)} axes, {len(KEY_EDITS)} keys and facts for {len(done)} items")


if __name__ == "__main__":
    main()
