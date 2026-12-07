# Where You Stand

A US political quiz that asks for real positions instead of agreement with
slogans, scores you on 31 separate issue axes plus an overall left–right
score, and shows which parties, voter groups, presidents and movements you're
closest to. A personal, non-commercial project. Not affiliated with any
university, company, party or campaign.

## What the quiz is

- **475 questions on 25 topics**, from taxes and housing to China and free
  speech. Every question names a concrete policy, says which case to picture
  (a scope line), defines its terms, and gives sourced background facts where
  a number matters. Tapping an answer shows a plain statement of what you'd be
  saying, so you can check it before moving on.
- **Six formats:** a ladder of positions (363 questions), exception follow-ups
  that ask about specific cases on one screen (27 questions, 113 cases),
  two-goal tradeoffs (34), how-often questions (25), agree/disagree with a
  defined statement (14) and factual beliefs (12). That's 561 scored answers.
- **Three lengths:** Quick (123 questions, about 30 minutes), Standard (172:
  a 22-question core plus 3 of 9 balanced blocks, about 45 minutes) and
  Everything (all 475, about 2 hours, in several sittings).
- "I don't know", "None of these fit" and Skip never count as a middle answer.

## How scoring works

Every rule here is in `app/src/app.js` and mirrored line for line in
`sim/evaluate.py`.

1. **Keys are set by hand.** `items/keying.txt` says which axes each question
   counts toward and in which direction. About 7 in 10 count toward the
   overall left–right score, almost all count toward an issue axis, and about
   80 count toward two.
2. **Answers map to a straight line.** On a question with n ordered answers,
   answer c scores `2c/(n−1) − 1`, from −1 to +1, times the key's sign.
3. **An axis score is the average** of the answers keyed to it, shown from
   −100 to +100. Each exception-follow-up case counts half as much as a full
   question. Two axes, Free speech and Federalism, weight answers that
   favor the left's and the right's causes equally, so the score reflects the
   principle rather than which side's cases came up.
4. **Scores appear only with 5 or more answers** on that axis. Each one shows
   a shaded range: an 80% band (±1.28 standard errors) whose spread is pulled
   toward a typical spread when there are few answers, so a score built on 5
   answers is visibly less certain than one built on 30.
5. **Closest matches** compare your scores with 84 reference profiles: 19
   parties and factions today, Pew's 9 voter types, 16 presidents (as they
   governed), 20 groups from US history, 10 ideologies and 10
   parties abroad. 19 of them (13 of today's parties and factions, 5
   presidents and 1 historical group) are placed by answering every question
   the way their members do in the politician simulation below; the rest are
   placed by hand on each axis from their documented positions. A group's
   page names the politicians behind a simulated placement.

The 31 axes, in eight families:

| Family | Axes |
|---|---|
| Economy | Taxes and redistribution · Business and labor rules · Health care and retirement · Housing and growth · Trade |
| Environment and technology | Environment and energy · Technology and AI · Privacy |
| Morals and culture | Abortion and moral issues · Sexuality and gender identity · Religion in public life · Family and gender roles |
| Identity and nation | Race and equity · Immigration · National identity |
| Order and liberty | Crime and policing · Guns · Drugs and vice laws · Health and safety rules · Free speech |
| Government and trust | Checks on power · Elections · Trust in government · Trust in experts and media · Populism · Federalism · Education |
| The world | Global engagement · Use of force · China |
| Values | Underlying values |

## How it's checked without survey data

There are no real respondents yet, so the checks test whether the quiz turns
known positions into the right scores. They can't show how real people
answer.

- **Politician simulation** (`sim/`): 135 major US politicians answer every
  question from their public record (11 faction templates plus individual
  overrides). Expectations were written before scoring. Current results: the
  overall score separates the parties almost perfectly (AUC .9997); 20 of 20
  expected within-party orderings hold; 398 of 442 expected axis signs hold;
  the expected group is the top match for 119 of 135 politicians and in the
  top five for 133.
- **Roll-call check** (`sim/voteview_check.py`): for the 79 simulated
  politicians who served in Congress since 1997, the simulated overall score
  correlates r = .93 with DW-NOMINATE's first dimension from Voteview. The
  biggest gaps are known roll-call blind spots: NOMINATE rates Ocasio-Cortez,
  Omar, Tlaib and Pressley as moderate Democrats because they sometimes vote
  no alongside Republicans when a bill doesn't go far enough (Voteview has
  written up why), and it puts Rand and Ron Paul near the far right. A few
  centrist Democrats (Cuellar, Tester, Gottheimer) also land further left in
  their votes than in the quiz, and are flagged for review.
- **Question rules** (`scripts/validate_items.py`): word limits, a scope line,
  no party cues, every answer statement specific, every fact sourced and dated.
  0 errors; the 96 warnings are all reading level above grade 8 (mostly
  grades 9–10).
- **Balance audit** (`reports/item_audit.md`): where today's law sits on each
  answer ladder, lopsided answer wording, near-duplicate questions. Every flag
  has a recorded decision (`items/audit_decisions.json`); a new flag shows as
  OPEN.
- **Browser tests** (`tests/test_app.py`): every length clicked through end to
  end, scoring checked against the Python port, accessibility checked with
  axe-core (WCAG 2.2 AA, light and dark, phone and desktop widths) under the
  site's content security policy.

## Privacy

Answers stay on the device unless the person ticks an unticked-by-default box
to save them anonymously, and nothing is saved for anyone who says they're
under 18. Saved answers carry a random code, never a name, email or IP
address. Details in [`docs/privacy-notice.md`](docs/privacy-notice.md).

## Status

The question bank is a draft that has had three full passes in December 2026
(an ambiguity pass, an accuracy pass and an overhaul). Every change is listed
question by question in
[`reports/december_2026_changes.md`](reports/december_2026_changes.md) and
logged in `items/review_log.csv`. It hasn't been taken by real respondents at
scale; what that leaves uncertain is in
[`docs/limitations.md`](docs/limitations.md). The next steps, if it ever gets them,
are in [`docs/question-bank-plan.md`](docs/question-bank-plan.md) §8–9 and
[`docs/preregistration.md`](docs/preregistration.md); the reviewer kit is in
`review/`.

### The national survey models are separate

Before the quiz bank existed, this repo fitted models to the General Social
Survey (2016–2024) and ANES 2024 to see how many dimensions American opinion
really has ([`reports/RESULTS.md`](reports/RESULTS.md),
[`reports/anes/RESULTS.md`](reports/anes/RESULTS.md)). They found one strong
general left–right factor plus several weaker specific ones, which shaped the
quiz's overall score and its axis families. **The site doesn't use those
models:** its questions aren't the surveys' questions, so the quiz scores with
the hand-set keys above. `model/` and `scorer/` hold the survey models and a
TypeScript scorer for them.

## Run it

```bash
python3 -m pip install -r requirements.txt
npm install                               # Node 22.18+; also installs axe-core for the tests

# rebuild the question bank from its sources, then the site (in this order)
python3 scripts/revisions/statements/run_all.py
python3 scripts/revisions/rev_2026_10_15_clarity.py
python3 scripts/revisions/rev_2026_12_06_ambiguity.py
python3 scripts/revisions/rev_2026_12_06_accuracy.py
python3 scripts/revisions/rev_2026_12_06_overhaul.py
python3 scripts/build_app.py              # writes app/dist; open app/dist/index.html

# checks
python3 scripts/validate_items.py
python3 scripts/coverage.py
python3 scripts/audit_items.py
python3 scripts/make_review_kit.py        # reviewer packet and sheet in review/
python3 scripts/changes_report.py         # reports/december_2026_changes.md
python3 sim/evaluate.py > sim/out/evaluation.txt
python3 sim/voteview_check.py             # needs the data branch's Voteview file
npm test
python3 -m pytest -q tests/               # about 5 minutes, includes browser tests
```

Deploying on Netlify, and downloading saved responses, are covered in
[`app/README.md`](app/README.md).

## Layout

| Path | What |
|---|---|
| `items/drafts/` | The question bank: one file per topic, plus `core_v0.json` |
| `items/blueprint.csv`, `items/coverage.csv` | Subtopics each topic must cover, and what's written |
| `items/keying.txt` | Which axes each question counts toward, and in which direction |
| `items/statements/` | The "what you'd be saying" line for every answer |
| `items/modules/` | Intro, priorities, comparison groups, quality checks, optional about-you questions, the Quick selection |
| `items/pilot_design.json` | The core plus 9 balanced blocks behind the Standard length |
| `scripts/revisions/` | Every change to the bank, as scripts that rebuild it from source |
| `scripts/build_app.py` | Builds the site into `app/dist` |
| `scripts/validate_items.py`, `coverage.py`, `audit_items.py` | Question rules, coverage, balance audit (decisions in `items/audit_decisions.json`) |
| `app/` | The site: `src/app.js`, `src/style.css`, `src/config.js` |
| `netlify/functions/` | Saving responses (`submit.mjs`) and downloading them (`export.mjs`) |
| `scripts/download_responses.py`, `scripts/pilot_responses.py` | Download saved responses; turn them into analysis files |
| `sim/` | Politician simulation and the Voteview check |
| `review/` | Reviewer packet and sheet for two-sided review |
| `docs/` | Writing standard, question-bank plan, preregistration, privacy notice, limitations |
| `pipeline/`, `model/`, `scorer/`, `reports/` | The national survey models (not used by the site) |
| `DATA.md`, `scripts/fetch_public_data.py`, `.github/workflows/` | Survey and Voteview data, fetched onto the `data` branch |

## Licenses

Code: MIT. Item parameters and reports: CC BY 4.0. Survey item wordings
belong to their sources and are used with attribution.
