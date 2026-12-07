# Known limitations

Honest list, kept current. Every item here should either get fixed or stay
visible on the results page. The first part is about the quiz the site runs;
the second is about the national survey models (v0.2: GSS model + ANES 2024
bifactor model), which the site doesn't use.

# Part 1: The quiz on the site (as of 2026-12-07)

## How it scores

- **Keys are set by hand, not estimated.** Which axes each question counts
  toward, and in which direction, is a judgment written in
  `items/keying.txt`. No real answers have tested it. The politician
  simulation and the roll-call check (below) can catch keys that turn known
  positions into wrong scores, but not keys that are merely weak.
- **Every answer step counts the same.** An answer ladder is scored as evenly
  spaced points from −1 to +1. Real people may treat the step from "keep
  today's law" to "small change" as bigger or smaller than the next step.
  Estimating step sizes needs real answers.
- **Questions count equally.** A question that tells left from right well and
  one that barely does get the same weight. Follow-up cases count half.
- **The ranges aren't calibrated.** The shaded band is a rough 80% range from
  the number of answers and how much they agree, pulled toward a typical
  spread when there are few answers. Without retest data it can't be checked.
- **Axes are hypotheses.** The 31 axes come from the question-bank plan and
  the national survey models, not from factor analysis of quiz answers. Some
  may merge once real answers exist (for example Trust in
  government and Trust in experts and media).

## How it's checked

- **The simulation checks consistency, not validity.** The 135 simulated
  politicians answer from their public records, coded by the same person who
  wrote the questions. Good agreement shows the keys turn those records into
  the expected scores; it doesn't show how ordinary people read the questions.
- **The roll-call check has its own blind spots.** DW-NOMINATE rates some
  members who vote no from the far left or the libertarian right as moderate
  or extreme for reasons unrelated to their views. Of the 79 members compared,
  a few centrist Democrats sit further left in their votes than in the quiz;
  they are flagged, not adjusted.
- **No think-aloud interviews yet.** The ambiguity pass checked every
  question for one meaning, but only real readers can confirm two people read
  a question the same way (`review/README.md`).

## Wording and facts

- **Reading level.** 96 questions read above grade 8 on the Flesch–Kincaid
  formula, mostly at grades 9–10, because policy words like "government",
  "federal" and "immigration" count as hard words. The hardest were rewritten
  in December 2026; the rest are listed in `reports/item_audit.md`.
- **Facts date.** Every stated fact is sourced and dated (last full check
  2026-12-06). Numbers like federal spending, wealth shares, visa counts and
  state-law counts change every year and need re-checking; the validator
  warns when a fact record is missing.
- **Answer wording is sometimes uneven in length.** 56 questions have one
  side's answers noticeably longer, almost always because those answers carry
  conditions the other side doesn't need. Each has a recorded decision in
  `items/audit_decisions.json`.

## Comparison groups

- **Most groups are placed by hand.** 19 of 84 groups are placed by having
  their leading politicians answer the whole quiz; the rest (voter types,
  earlier presidents, historical groups, ideologies, parties abroad and six
  of today's factions) are placed by hand on each axis from documented
  positions, and compared only on the axes they took positions on.

# Part 2: The national survey models

## What the current model is

A 7-dimension graded response model calibrated on the General Social Survey,
2016–2024 (about 15,700 adults, weighted with `wtssps`). It is a *calibration
of existing national survey items*, not yet the quiz. It is the anchor the
quiz's own items will be linked to.

## Limits of the data

- **GSS item content is old-fashioned in places.** Several items date from the
  1970s (school prayer refers to a 1960s Supreme Court ruling; civil-liberties
  items ask about communists and "militarists"). They work statistically, but
  the quiz needs modern items linked to them.
- **Missing domains (GSS model).** GSS barely asks about foreign policy,
  trade, democratic norms or populism. The ANES 2024 model covers these;
  AI/technology is still missing from both.
- **The economic dimension (ECON) has only 4 items** (the GSS "help" and
  income-differences items). Its reliability is good (.84) but its content is
  narrow. ANES's 7-point scales will broaden it.
- **Split ballots.** Many GSS items are asked of only half or a third of the
  sample. The IRT model handles this, but some item pairs are never observed
  together, which limits the factor analysis (4 items had to be left out of it).
- **Mode change.** The GSS moved largely to the web from 2021. Pooling 2016–2024
  assumes items behave the same across modes; that is untested here.

## Limits of the method

- **Dimensions were chosen by exploratory factor analysis on the same data
  used to calibrate.** The held-out prediction test guards against overfitting
  answers, but not against choosing the structure on this sample. A
  confirmatory check on a separate dataset (ANES or a fresh sample) is still
  owed.
- **Seven hand overrides** of the factor-loading rule are documented in
  `model/params.json` ("overrides"), plus seven dropped items ("dropped_items").
- **Between-item model.** Every item measures exactly one dimension. Some items
  plainly cross-load (affirmative action loads on both economics and race).
  An ESEM/bifactor version is a planned comparison.
- **Item parameters were calibrated one dimension at a time**, then the
  correlations were estimated with the items fixed. A full joint
  multidimensional fit would be slightly more efficient.
- **Polychoric correlations use a pairwise two-step estimator.** Standard, but
  the matrix needed smoothing to be positive-definite.
- **Scores use importance sampling.** With 2,000 antithetic draws the Monte
  Carlo error is well under the reported uncertainty, but it is not zero.

## Limits of the interpretation

- **Institutional confidence (TRUST) is not left-right.** It barely varies by
  liberal/conservative self-label. It is reported as its own trait, not as an
  ideological position.
- **Civil-liberties tolerance (TOLER)** is only weakly related to left-right
  (correlation about .3 with moral traditionalism, near 0 with economics).
  This is a finding, not a bug: the Political Compass's "authoritarian" axis
  mixes this with social conservatism.
- **Directions are named, not judged.** "High" on a dimension means closer to
  the pole named in `params.json`; it is not better or worse.
- **Who is "average"** comes from the weighted GSS sample, not from quiz-takers.

## Added with the ANES 2024 model

- **One survey, one year.** The ANES model is calibrated on a single 2024
  election survey, fielded during a campaign. Items about Israel, Gaza,
  Ukraine and election integrity are tied to that moment, and several are
  among the strongest measures of the general factor. They need re-checking
  against later data before they anchor a quiz.
- **Mixed weights.** Pre- and post-election items are modelled together with
  the pre-election weight (`V240107a`); post-election items have about 10%
  fewer respondents.
- **Specific dimensions are less reliable (.57–.78) than the general factor
  (.95).** That is inherent to bifactor models; the quiz must show wider
  uncertainty on them.
- **The "GENDER" specific factor is really two items** (women seeking special
  favors; women complaining about discrimination). Other items assigned to it
  carry almost no specific variance. It needs more items before it means much.
- **Acquiescence is handled by design, not modelled.** Balanced batteries are
  kept on one dimension so agreement bias cancels, but there is no explicit
  acquiescence factor yet.
- **Two separate models.** GSS and ANES share no identically worded items in
  this version, so their scores are not on a common scale yet. Linking them
  needs anchor items asked in both, or a sample that answers both sets.
- **ANES respondent timings and voter validation files are not used yet.**
  They allow a speeder check and a validated-turnout check respectively.
