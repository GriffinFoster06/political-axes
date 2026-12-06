"""Accuracy pass, December 2026: things that make scores more accurate without survey data.

1. New questions where axes were thin. Housing had only 4 scored questions even in Full
   mode and China 6; four housing and two China questions bring them to 8. Their answer
   statements are in scripts/revisions/statements/D04.py and D22.py, and their simulated
   answers in sim/answers/D04.txt and D22.txt.
2. A rebuilt Quick list. The hand-picked list gave 22 of 31 axes four or fewer questions,
   so most Quick scores rested on 2 to 4 answers. The new list keeps every question
   already in Quick and adds the fewest questions needed so every axis has at least
   MIN_N scored answers (the app now shows an axis only from 5 answers on).
   Questions shown only as follow-ups are never picked, and among equally useful
   candidates the one that touches the most still-short axes wins.

Run after rev_2026_12_06_ambiguity.py:
    python3 scripts/revisions/rev_2026_12_06_accuracy.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DRAFTS = ROOT / "items" / "drafts"
KEYS = ROOT / "items" / "keying.txt"
QUICK = ROOT / "items" / "modules" / "quick.json"
MIN_N = 5          # must match MIN_N in app/src/app.js and sim/evaluate.py
QUICK_TARGET = 5   # scored answers per axis in Quick mode
QUICK_CAP = 8      # hand-picked questions are dropped while every axis they score stays above this

NEW_ITEMS = {
    "d04_housing_land_use.json": [
        {
            "id": "parking_minimums",
            "subtopic": "Permits and building rules",
            "axis": ["HOUSING"],
            "format": "position",
            "stem": "Should cities require new homes and apartment buildings to come with a minimum number of parking spaces?",
            "scope": "Rules that set a required number of off-street parking spaces per new home. Builders could still add as much parking as they want.",
            "options": [
                "No; builders decide how much parking to build, everywhere",
                "No minimums within a half mile of frequent public transit; keep them elsewhere",
                "Yes, keep parking minimums everywhere, including near transit",
            ],
            "definitions": [
                {"term": "frequent public transit", "text": "A train station, or a bus line that comes at least every 15 minutes at busy times.", "source": "descriptive"},
            ],
            "high_pole": "keep minimums",
        },
        {
            "id": "transit_apartments",
            "subtopic": "Permits and building rules",
            "axis": ["HOUSING"],
            "format": "position",
            "stem": "Should apartment buildings of up to 5 stories be allowed within a half mile of train stations, even on streets that now allow only houses?",
            "scope": "Cities and suburbs. Buildings would still have to meet safety and building codes. This is about the rule you want, not which level of government sets it.",
            "options": [
                "Yes, on every street within a half mile",
                "Only along main streets, not on side streets of houses",
                "No; keep each city's current height and zoning rules",
            ],
            "high_pole": "keep local rules",
        },
        {
            "id": "housing_permit_deadline",
            "subtopic": "Permits and building rules",
            "axis": ["HOUSING"],
            "format": "position",
            "stem": "Should cities have to decide on permits for new housing within 60 days?",
            "scope": "Permits for homes and apartment buildings that meet every zoning and building rule.",
            "options": [
                "Yes, and the permit is approved automatically if the city misses the deadline",
                "Yes, a 60-day deadline, but no automatic approval",
                "No fixed deadline; cities take the time they need to review each permit",
            ],
            "high_pole": "no deadline",
        },
        {
            "id": "infill_review",
            "subtopic": "Permits and building rules",
            "axis": ["HOUSING"],
            "format": "position",
            "stem": "Should new housing in built-up neighborhoods skip the long environmental reviews that opponents can use to delay it in court?",
            "scope": "State laws that can require long studies before building and let opponents sue. Projects would still have to follow pollution and safety laws.",
            "options": [
                "Yes, exempt all such housing",
                "Exempt only projects of 20 homes or fewer, or homes reserved for low-income families",
                "No; keep the full review for all housing",
            ],
            "high_pole": "keep the full review",
        },
    ],
    "d22_foreign_defense.json": [
        {
            "id": "china_students",
            "subtopic": "China: students and human rights",
            "axis": ["HAWK"],
            "format": "position",
            "stem": "Should the US limit student visas for citizens of China?",
            "scope": "Visas to study at US colleges and universities. Everyone would still go through today's background checks.",
            "options": [
                "No; treat them like students from any other country",
                "Limit them only in fields tied to the military or advanced technology",
                "Yes, sharply limit them in all fields",
            ],
            "high_pole": "sharply limit",
        },
        {
            "id": "china_rights_sanctions",
            "subtopic": "China: students and human rights",
            "axis": ["HAWK"],
            "format": "position",
            "stem": "Should the US use sanctions against China over human rights abuses?",
            "scope": "Reported abuses such as forced labor and mass detention of Uyghurs in Xinjiang, and the crackdown on protest in Hong Kong.",
            "options": [
                "No; keep human rights out of US sanctions on China",
                "Only targeted sanctions on the officials and companies directly involved",
                "Broad sanctions on trade with China, even if prices rise in the US",
            ],
            "high_pole": "broad sanctions",
        },
    ],
}

# New subtopics go at the end of items/blueprint.csv, so the build places the new questions
# last in their topic and the simulated answers' question numbers don't shift.
NEW_SUBTOPICS = [
    "D04,Housing & land use,Permits and building rules,HOUSING,4,2,position,core,Added in accuracy pass 2026-12-06",
    "D22,Foreign policy & defense,China: students and human rights,HAWK,2,1,position,core,Added in accuracy pass 2026-12-06",
]

NEW_KEYS = [
    "parking_minimums 0 HOUSING+",
    "transit_apartments 0 HOUSING+",
    "housing_permit_deadline 0 HOUSING+",
    "infill_review 0 HOUSING+",
    "china_students 0 CHINA+",
    "china_rights_sanctions 0 CHINA+",
]


def add_items():
    for fname, new in NEW_ITEMS.items():
        p = DRAFTS / fname
        d = json.loads(p.read_text())
        have = {it["id"] for it in d["items"]}
        add = [it for it in new if it["id"] not in have]
        if add:
            d["items"].extend(add)
            p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def add_subtopics():
    p = ROOT / "items" / "blueprint.csv"
    text = p.read_bytes().decode()
    nl = "\r\n" if "\r\n" in text else "\n"
    add = [r for r in NEW_SUBTOPICS if "," + r.split(",")[2] + "," not in text]
    if add:
        p.write_bytes((text.rstrip("\r\n") + nl + nl.join(add) + nl).encode())


def add_keys():
    lines = KEYS.read_text().splitlines()
    have = {l.split("#")[0].split()[0] for l in lines if l.split("#")[0].strip()}
    add = [k for k in NEW_KEYS if k.split()[0] not in have]
    if add:
        lines += ["", "# Accuracy pass, December 2026: questions for thin axes"] + add
        KEYS.write_text("\n".join(lines) + "\n")


def load_keys():
    keys = {}
    for l in KEYS.read_text().splitlines():
        t = l.split("#")[0].split()
        if t:
            keys[t[0]] = t[1:]
    return keys


def rebuild_quick():
    keys = load_keys()
    items = {}
    for p in sorted(DRAFTS.glob("*.json")):  # noqa: B007
        for it in json.loads(p.read_text())["items"]:
            items[it["id"]] = it

    def units(i):
        it = items[i]
        if it.get("issue_map_only"):
            return []
        return [c["id"] for c in it["cases"]] if it["format"] == "exceptions" else [i]

    def axes(u, i):
        k = keys.get(u) or keys.get(i) or []
        out = {t[:-1] for t in k[1:] if t[-1] in "+-"}
        if k and k[0] != "0":
            out.add("G")
        return out

    load = {i: [a for u in units(i) for a in axes(u, i)] for i in items}
    all_axes = {a for v in load.values() for a in v}
    q = json.loads(QUICK.read_text())
    base = [i for i in q.get("base_ids", q["ids"]) if i in items]
    chosen = list(base)
    count = {a: 0 for a in all_axes}
    for i in chosen:
        for a in load[i]:
            count[a] += 1

    def gain(i):
        return sum(1 for a in load[i] if count[a] < QUICK_TARGET)

    pool = [i for i in items if i not in chosen and not items[i].get("show_if") and load[i]]
    while any(count[a] < QUICK_TARGET for a in all_axes):
        best = max(pool, key=lambda i: (gain(i), -len(units(i)), i))
        if gain(best) == 0:
            break
        chosen.append(best)
        pool.remove(best)
        for a in load[best]:
            count[a] += 1
    # Trim: drop hand-picked questions whose axes all stay above QUICK_CAP without them,
    # longest first (exception questions with many cases take the most time).
    # Never trim the 16 core questions or a question that opens a follow-up.
    followups = {k for it in items.values() if isinstance(it.get("show_if"), dict) for k in it["show_if"]}
    core = {it["id"] for it in json.loads((DRAFTS / "core_v0.json").read_text())["items"]}
    for i in sorted(base, key=lambda i: (-len(units(i)), i)):
        if i in followups or i in core or not load[i] or ("G" in load[i] and count["G"] <= 60):
            continue
        if all(count[a] - load[i].count(a) >= QUICK_CAP for a in set(load[i])):
            chosen.remove(i)
            for a in load[i]:
                count[a] -= 1
    short = sorted(a for a in all_axes if count[a] < QUICK_TARGET)
    q["base_ids"] = base
    q["dropped_from_base"] = [i for i in base if i not in chosen]
    q["ids"] = chosen
    q["note"] = ("Quick mode (~30 minutes): the hand-picked questions in base_ids, plus the fewest extra "
                 f"questions needed so every axis gets at least {QUICK_TARGET} scored answers, minus hand-picked "
                 f"questions on axes that keep more than {QUICK_CAP} without them. Rebuilt by "
                 "scripts/revisions/rev_2026_12_06_accuracy.py; edit base_ids, not ids.")
    QUICK.write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    return len(base), len(chosen), short


def main():
    add_subtopics()
    add_items()
    add_keys()
    nb, nq, short = rebuild_quick()
    print(f"Quick: {nb} hand-picked + {nq - nb} added = {nq} questions; axes still short: {short or 'none'}")


if __name__ == "__main__":
    main()
