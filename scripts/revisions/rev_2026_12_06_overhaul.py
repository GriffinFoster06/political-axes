"""Overhaul pass, December 2026: every remaining unverified fact checked, plus audit fixes.

1. Facts. Every fact record still marked "verify": true was checked against a current
   source on 2026-12-06. Records below replace the old ones for each item. Where a check
   changed what a question says (the fiscal 2026 deficit, the 2025 ruling on handgun sales
   to 18-to-20-year-olds, aid-in-dying states, the Ten Commandments rulings, immigrant
   Medicaid rules from October 2026, green cards at about 1.3 million a year), the wording
   change is in scripts/revisions/statements/Dxx.py with a reason starting "Overhaul:".
   The finishing check also sourced every number stated as today's fact in a scope or
   background line (federal spending, wealth and income shares, Medicare surcharges,
   permit review times, Germany's board rules, marijuana's federal status, visa counts,
   the poverty line, qualified immunity, and others), so no factual line is unsourced.
2. Definitions. "Viability" (abortion_rule) now cites ACOG/SMFM (DEFS_CHECKED).
3. Options. One option is appended where today's law sat at the far end of a ladder and a
   real position lies beyond it (OPTION_ADDS). Appending keeps every existing answer code,
   so the simulated politicians' answer files stay valid; the two templates that hold the
   new position are updated in sim/answers/.
4. Topic names. "Crime, policing & punishment" gets its comma; "Values (cross-cutting)"
   becomes "Underlying values" (DOMAIN_RENAMES).
5. Audit. Decisions on every flag in reports/item_audit.md are in items/audit_decisions.json.

Run after rev_2026_12_06_accuracy.py:
    python3 scripts/revisions/rev_2026_12_06_overhaul.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DRAFTS = ROOT / "items" / "drafts"
CHECKED = "2026-12-06"

# item id -> [(claim, source)]; replaces every earlier fact record for that item
FACTS = {
    "min_wage": [("Federal minimum wage is $7.25 an hour, unchanged since July 24, 2009", "US Department of Labor; FRED series STTMINWGFG")],
    "handgun_purchase": [("Licensed dealers must run a background check; federal law does not require one for most private sales", "18 U.S.C. 922(t); Brady Handgun Violence Prevention Act")],
    "status_policy": [("Unauthorized immigrant population estimated at about 14 million in 2023, the most recent full Pew estimate, with a decline under way in 2025", "Pew Research Center estimates (2025)")],
    "low_income_tax": [("About 40% of households (39.6%) owed no federal income tax in 2025", "Tax Policy Center, 'Who Will Pay No Federal Individual Income Tax in 2025?'")],
    "wealth_tax": [("Households with net worth above $50 million are well under 0.1% of US households", "Federal Reserve Survey of Consumer Finances; Saez and Zucman wealth tax estimates")],
    "estate_tax_level": [("Estate tax exemption $15 million per person from 2026 at a 40% top rate; fewer than 1 in 1,000 estates owe tax", "P.L. 119-21 (2025); Joint Committee on Taxation; Tax Policy Center")],
    "child_benefit_level": [("Child Tax Credit up to $2,200 per child for 2025 and 2026; refundable portion up to $1,700, so low earners get only part", "P.L. 119-21; IRS 2026 inflation adjustments (Rev. Proc. 2025-32); CBPP")],
    "deficit_approach": [("Federal deficit was $2.0 trillion in fiscal year 2026, up from about $1.8 trillion in 2025", "Congressional Budget Office, Monthly Budget Review: Summary for Fiscal Year 2026 (Nov. 9, 2026)")],
    "right_to_work": [("26 states have right-to-work laws; Michigan's repeal took effect in 2024", "Economic Policy Institute and Ballotpedia state lists (2026)")],
    "licensing": [("About 1 in 5 employed people hold an active license or certification, mostly government-required licenses", "US Bureau of Labor Statistics, Current Population Survey")],
    "medicaid_work": [("Expansion adults 19-64 must show 80 hours a month of work, service or school, with exemptions; states must start by Jan. 1, 2027", "P.L. 119-21 (2025), sec. 71119; KFF")],
    "immigrant_health_benefits": [("From Oct. 1, 2026, federal Medicaid and CHIP limited to green card holders (usually after a 5-year wait), Cuban and Haitian entrants and COFA migrants; refugees and asylees without green cards lose eligibility", "P.L. 119-21 sec. 71109; KFF (Sept. 2026)")],
    "rent_vouchers": [("Only about 1 in 4 households eligible for federal rental assistance receive it", "Center on Budget and Policy Priorities analysis of HUD data")],
    "border_device_search": [("Basic device searches need no suspicion; advanced searches with external equipment need reasonable suspicion or a national security concern", "CBP Directive 3340-049B, effective Jan. 1, 2026")],
    "minors_transition": [("27 states ban gender-transition care for minors; United States v. Skrmetti (2025) upheld Tennessee's ban", "Movement Advancement Project / HRC (2026); 605 U.S. ___ (2025)")],
    "ten_commandments": [("Louisiana, Texas and Arkansas passed classroom display laws; the en banc Fifth Circuit let Louisiana's law take effect (Feb. 2026) and upheld Texas's 9-8 (Apr. 2026)", "Roake v. Brumley (5th Cir. 2026); Nathan v. Alamo Heights ISD (5th Cir. 2026)")],
    "legal_immigration_level": [("1.36 million green cards in fiscal 2024 and 1.32 million in fiscal 2025", "DHS Office of Homeland Security Statistics; Pew Research Center (June 2026)")],
    "skills_vs_family": [("Family-sponsored categories were 66.8% of green cards in fiscal 2025", "DHS Office of Homeland Security Statistics via USAFacts")],
    "federal_size": [("Federal outlays were $7.4 trillion in fiscal year 2026, about 23% of GDP", "Congressional Budget Office, Monthly Budget Review: Summary for Fiscal Year 2026 (Nov. 9, 2026); CBO Budget and Economic Outlook 2026-2036")],
    "fair_small_gaps": [("Top 1% of households held 32.5% of household net worth in Q2 2026; the bottom 50% held 2.3%", "Federal Reserve Distributional Financial Accounts (FRED series WFRBST01134), released Sept. 2026")],
    "medicare_means_test": [("2026 Part B standard premium $202.90 a month; income-related surcharges start above $109,000 (single), reaching $689.90 a month at the top", "CMS 2026 Medicare Parts A and B premiums fact sheet; SSA POMS HI 01101.020")],
    "inequality_tradeoff": [("Top 10% of families received 48.3% of pre-tax income (including capital gains) in 2024", "Saez, 'Striking it Richer: The Evolution of Top Incomes in the United States' (2024 estimates)")],
    "workers_on_boards": [("Germany: employees elect one third of the supervisory board at companies with more than 500 workers and half at companies with more than 2,000", "One-Third Participation Act (DrittelbG) and Codetermination Act 1976 (MitbestG); German federal administration portal")],
    "permitting_tradeoff": [("Environmental impact statements completed 2021-2024 took a median 2.4 years from notice of intent to final statement; 2010-2018 reviews averaged 4.5 years to decision", "Council on Environmental Quality, EIS Timelines report (Jan. 13, 2025) and 2020 report")],
    "marijuana_law": [("24 states plus DC allow adult recreational use; no state was added in the November 2026 elections", "Ballotpedia; Ohio State Moritz College of Law Drug Enforcement and Policy Center (2026)"),
                      ("Since April 2026, FDA-approved and state-licensed medical marijuana is in Schedule III; recreational marijuana remains in Schedule I while a broader rescheduling is considered", "DOJ/DEA final rule, 91 Fed. Reg. 22714 (Apr. 28, 2026)")],
    "concealed_carry": [("29 states allow permitless concealed carry; none added since South Carolina in March 2024 (North Carolina's bill has not become law)", "US Concealed Carry Association list (2026); Bearing Arms (May 2026)")],
    "abortion_pills_mail": [("FDA label approves mifepristone with misoprostol through 70 days (10 weeks) of pregnancy", "Mifeprex prescribing information (FDA, 2023)"),
                            ("Telehealth prescribing and mail dispensing remain allowed under FDA's 2023 rules; the Supreme Court stayed a Fifth Circuit order reinstating in-person dispensing on May 14, 2026, and an FDA review is under way", "Louisiana v. FDA; KFF (May 2026); UCLA Center on Reproductive Health mifepristone tracker (Aug. 2026)")],
    "top_income_tax": [("Top federal individual income tax rate is 37%, made permanent by Public Law 119-21 (July 2025)", "IRS; Public Law 119-21")],
    "court_expansion": [("The Supreme Court has had nine seats since the Judiciary Act of 1869", "Judiciary Act of 1869 (16 Stat. 44); Federal Judicial Center")],
    "social_media_min_age": [("Major platforms require users to be at least 13, the age below which the federal children's privacy law requires parental consent to collect data", "Children's Online Privacy Protection Act, 15 U.S.C. 6501-6506; platform terms of service")],
    "cash_aid_level": [("HHS poverty guideline for a family of four is $33,000 in 2026 (48 states and DC)", "HHS 2026 Poverty Guidelines, Federal Register 2026-00755 (Jan. 15, 2026)")],
    "temp_workers_seasonal": [("435,980 H-2A seasonal farm positions certified in fiscal year 2026", "DOL Office of Foreign Labor Certification, H-2A Selected Statistics FY2026 Q4"),
                              ("H-2B seasonal non-farm cap is 66,000 a year; DHS added 64,716 supplemental visas for fiscal 2026", "INA 214(g)(1)(B); DHS-DOL temporary final rule, Federal Register 2026-02131 (Feb. 3, 2026)")],
    "temp_workers_skilled": [("H-1B cap is 65,000 a year plus 20,000 for holders of US master's degrees or higher; universities and nonprofit research groups are exempt from the cap", "INA 214(g)(1)(A), (g)(5); USCIS FY2027 cap announcement (July 2026)")],
    "qualified_immunity": [("Officials are shielded from money damages unless they violated clearly established law; no case directly on point is required, but precedent must place the question beyond debate", "Harlow v. Fitzgerald, 457 U.S. 800 (1982); Ashcroft v. al-Kidd, 563 U.S. 731, 741 (2011)"),
                           ("In a study of 1,183 suits against police, under 4% of cases where the defense could be raised were dismissed on qualified immunity grounds", "Schwartz, 'How Qualified Immunity Fails,' 127 Yale L.J. 2 (2017)")],
    "gun_purchase_age": [("18 U.S.C. 922(b)(1) bars dealer handgun sales under 21; the Fifth Circuit held this unconstitutional for 18-to-20-year-olds (Jan. 2025) and DOJ did not seek review; the Fourth Circuit upheld it", "Reese v. ATF, 127 F.4th 583 (5th Cir. 2025); McCoy v. ATF (4th Cir. 2025)")],
    "aid_in_dying": [("Medical aid in dying is authorized in 13 states and DC, including Delaware (2025), Illinois (2025) and New York (2026)", "Compassion & Choices (2026); CNN fact sheet")],
    "ballot_measures": [("26 states provide statewide citizen initiatives or popular referendums; there is no national initiative", "Ballotpedia; National Conference of State Legislatures")],
    "defense_spending": [("National defense spending roughly $0.9-1.0 trillion in fiscal 2026 including 2025 reconciliation funds, more than the next several countries combined", "CBO; SIPRI Military Expenditure Database")],
    "foreign_aid_level": [("US foreign aid historically about 1% of federal outlays", "KFF; Congressional Research Service"),
                          ("USAID ceased operations July 1, 2025, remaining programs moved to State; Rescissions Act of 2025 canceled about $8 billion in foreign aid", "State Department; H.R. 4, Rescissions Act of 2025")],
    "international_courts": [("The US signed the Rome Statute but never ratified it and withdrew its signature in 2002; sanctions on ICC officials imposed in 2020 and 2025", "UN Treaty Collection; Executive Order 14203 (2025)")],
}


# Definitions checked against their source: item id -> (term, source)
DEFS_CHECKED = {
    "abortion_rule": ("viability", "ACOG/SMFM Obstetric Care Consensus No. 6, Periviable Birth (periviable period 20 0/7 to 25 6/7 weeks; outcomes near 22-24 weeks)"),
}


def update_defs():
    for p in sorted(DRAFTS.glob("*.json")):
        data = json.loads(p.read_text())
        changed = False
        for it in data["items"]:
            if it["id"] in DEFS_CHECKED:
                term, source = DEFS_CHECKED[it["id"]]
                for d in it.get("definitions") or []:
                    if d["term"] == term and (d.get("verify") or d.get("source") != source):
                        d["source"] = source
                        d.pop("verify", None)
                        changed = True
        if changed:
            p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


# item id -> option appended at the far end of its ladder. Only where today's law sat at one
# end of the ladder and a real position lies beyond it. Appending keeps every existing answer
# code (and so the simulated politicians' answer files) valid.
OPTION_ADDS = {
    # Restoring removed monuments is federal policy since the March 2025 executive order
    # "Restoring Truth and Sanity to American History" (the Albert Pike statue was reinstalled
    # in Washington in October 2025), so "keep them as they are" was no longer the far end.
    "confederate_monuments": "Put back ones that were removed, and keep the rest as they are",
}


def add_options():
    done = set()
    for p in sorted(DRAFTS.glob("*.json")):
        data = json.loads(p.read_text())
        changed = False
        for it in data["items"]:
            new = OPTION_ADDS.get(it["id"])
            if new is None:
                continue
            done.add(it["id"])
            if it["options"][-1] != new:
                assert new not in it["options"], it["id"]
                it["options"].append(new)
                changed = True
        if changed:
            p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    assert done == set(OPTION_ADDS), set(OPTION_ADDS) - done


# Topic names shown at the top of each question. "Crime policing & punishment" read as
# "crime-policing"; "(cross-cutting)" is jargon. Applied to the blueprint (which the site
# reads) and to each draft file's "domain" field.
DOMAIN_RENAMES = {
    "Crime policing & punishment": "Crime, policing & punishment",
    "Values (cross-cutting)": "Underlying values",
}


def rename_domains():
    bp = ROOT / "items" / "blueprint.csv"
    raw = bp.read_bytes().decode("utf-8")
    new = raw
    for a, b in DOMAIN_RENAMES.items():
        new = new.replace("," + a + ",", "," + (f'"{b}"' if "," in b else b) + ",")
    if new != raw:
        bp.write_bytes(new.encode("utf-8"))
    for p in sorted(DRAFTS.glob("*.json")):
        data = json.loads(p.read_text())
        if data.get("domain") in DOMAIN_RENAMES:
            data["domain"] = DOMAIN_RENAMES[data["domain"]]
            p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def update_facts():
    done = set()
    for p in sorted(DRAFTS.glob("*.json")):
        data = json.loads(p.read_text())
        changed = False
        for it in data["items"]:
            if it["id"] not in FACTS:
                continue
            new = [{"claim": c, "source": s, "checked": CHECKED, "verify": False} for c, s in FACTS[it["id"]]]
            if it.get("facts") != new:
                it["facts"] = new
                changed = True
            done.add(it["id"])
        if changed:
            p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    assert done == set(FACTS), set(FACTS) - done
    left = [it["id"] for p in DRAFTS.glob("*.json") for it in json.loads(p.read_text())["items"]
            for f in it.get("facts") or [] if f.get("verify")]
    return len(done), left


def main():
    update_defs()
    add_options()
    rename_domains()
    n, left = update_facts()
    print(f"fact records updated for {n} items; still unverified: {left or 'none'}")


if __name__ == "__main__":
    main()
