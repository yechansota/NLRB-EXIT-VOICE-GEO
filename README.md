# When Nobody Can Leave: Labor-Market Slack, Right-to-Work Law, and Employer Retaliation Against Union Activity, 2013-2025

**When the labor market freezes, employees don't just stay — they organize. This project traces *where* that pattern shows up most sharply, using 12 years of NLRB case data (2013–2025).**

---

## Motivation — HR's Red Flag Means Something Different in Labor Relations

To an HR practitioner, **spiking turnover** is an obvious red flag. People leaving means recruiting costs, training costs, organizational churn.
But from a **Labor Relations perspective, the opposite situation can be more dangerous** — when turnover is *abnormally low*.

When employees are dissatisfied, they have two basic paths: **leave (Exit), or stay and speak up (Voice).** This is the classic framework from economist Albert O. Hirschman's 1970 book [*Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States*](https://www.hup.harvard.edu/books/9780674276604) (Harvard University Press). Hirschman defined Voice as any attempt "to change, rather than to escape from" an objectionable state of affairs — whether through individual complaint or collective action. So what happens when the Exit door closes? When automation and slower hiring shrink job openings and switching jobs gets harder, employees don't simply give up — **they stay and organize.** They gather coworkers, form groups, and build unions to confront their employer.

Can this hypothesis be tested with data? If it holds, then **as the labor market freezes and employees "can't leave" (quit rates fall), charges of anti-union discrimination — firings, discipline, or transfers triggered by union activity, violations of Section 8(a)(3) of the National Labor Relations Act — should rise.**

**The main project confirmed this pattern at the national level** (correlation r = −0.556 on the current January 2013 – September 2025 data, a strong negative relationship). As quit rates fell, the share of discrimination charges climbed.

But national averages hide a lot. Any practitioner would naturally push one level deeper. Where in the country does this effect hit hardest? Does the pattern change between states with and without **Right-to-Work laws** — the single most consequential fault line in U.S. labor policy, which bans mandatory union membership? Are large workplaces or small ones more sensitive to labor-market shifts? And does the labor market shape not just *when* a charge gets filed, but *how the case ends* — settlement versus withdrawal?

This project answers those four questions by joining the same NLRB data (267,170 cases, January 2013 – September 2025) with state identifiers, workplace size, and case-outcome variables.

---

## Key Results at a Glance

The "quits fall → discrimination charges rise" pattern is **far from uniform across the country.** Five findings, in story order:

1. **Where is it strongest?** → 9 of the 10 states with the strongest effect are **non-Right-to-Work states.** California, New York, and Pennsylvania lead.
2. **Why the split?** → **Right-to-Work is the fault line.** In RTW states, where union organizing is harder, the same labor-market signal carries roughly **half** the effect.
3. **The decisive case: the South** → 14 of the 17 Southern jurisdictions (16 states + DC) are RTW — and the South is exactly where the effect is **weakest** (regional average less than half the rest of the country).
4. **Which workplaces?** → **Small-to-medium establishments (21–500 employees)** are the most sensitive. The effect fades at both extremes.
5. **How cases end** → When the labor market is tight, discrimination cases **settle more often** — a sign that employees with somewhere to go push their cases further. (This effect is small and only partly survives the timing checks, so treat it as suggestive.)

**The practical takeaway:** low turnover doesn't automatically mean "engaged workforce." When quit rates fall, employees who would otherwise leave stay and raise concerns instead, so fair treatment, consistent discipline and legal compliance matter most in exactly those periods — especially in **non-RTW states, in workplaces of 21–500 people.**

---

## Findings

### Finding 1 — Where It's Strongest: The State Map

<img width="1763" height="2334" alt="h1_state_heterogeneity" src="figures/h1_state_heterogeneity.png" />

Across the 53 analyzable jurisdictions (50 states + DC + Puerto Rico + the Virgin Islands; Guam is excluded for insufficient data), **41 show the "quits fall → discrimination charges rise" pattern**, and in 24 of them the relationship is statistically clear. In the chart above, the picture jumps out: **navy bars (non-RTW states) cluster on the left (strong effects), while gold bars (RTW states) scatter to the right (weak or reversed).**

Narrowing to the **Top 10 states** makes the pattern even sharper. (Nine of the ten have at least 2,500 CA cases each. New Hampshire, in 10th place, has only 373 cases and 128 months of data, so its rank is less certain than the others.)

<img width="1923" height="1263" alt="h1b_top10_states" src="figures/h1b_top10_states.png" />

| Rank | State | Effect (r) | RTW status |
|------|-------|------|-----|
| 1 | California (CA) | −0.421 | Non-RTW |
| 2 | New York (NY) | −0.386 | Non-RTW |
| 3 | Pennsylvania (PA) | −0.377 | Non-RTW |
| 4 | New Jersey (NJ) | −0.298 | Non-RTW |
| 5 | Puerto Rico (PR) | −0.291 | Non-RTW |
| 6 | Ohio (OH) | −0.280 | Non-RTW |
| 7 | Massachusetts (MA) | −0.258 | Non-RTW |
| 8 | Michigan (MI) | −0.253 | RTW |
| 9 | Minnesota (MN) | −0.241 | Non-RTW |
| 10 | New Hampshire (NH) | −0.237 | Non-RTW |

**Nine of the Top 10 are non-RTW states, and together these ten hold 45% of all CA cases (unfair labor practice charges against employers).** The lone RTW state on the list — Michigan — was Right-to-Work only from March 2013 to February 2024 (the repeal was signed in March 2023 and took effect in February 2024) and carries a powerful auto-union tradition (UAW), making it an atypical case.

This Top 10 ranking is a pattern seen by eye, not a formal test. The real evidence for *why* the effect concentrates in non-RTW states comes in the next finding.

At the other end, states where the pattern is weak or reversed are mostly RTW jurisdictions (9 of the 12 with a positive sign, including Arkansas, Georgia, South Dakota, and Louisiana). None of those "reversed" signals is statistically meaningful, and most come from small-sample states — best read as noise, not as evidence of a genuine opposite effect.

### Finding 2 — Why the Split: Right-to-Work Is the Fault Line

<img width="2270" height="1139" alt="h2_rtw_comparison" src="figures/h2_rtw_comparison.png" />

This finding formally tests what Finding 1 suggested by eye. Because the NLRB's jurisdiction covers not just the 50 states but also DC and U.S. territories (Guam, Puerto Rico, the Virgin Islands), the data contains 54 jurisdictions in total. We split them into 27 RTW states and 27 non-RTW jurisdictions (23 states plus DC, Guam, Puerto Rico, and the Virgin Islands) and compared the two groups directly. (Note: Guam has a local right-to-work statute, but with only 60 cases — 0.02% of the data — its placement in the non-RTW group has no measurable effect on the results.)

The conclusion is clear — **in non-RTW states, where union organizing is unrestricted, the effect is roughly twice as strong.**

| Group | Effect (r) | Reading |
|-------|---------------|------|
| **Non-RTW jurisdictions** (27) | **−0.598** | Labor-market signal translates strongly into discrimination charges |
| **RTW states** (27, all actual states) | **−0.321** | Same signal, about half the effect |

The difference is statistically solid (interaction test, p = 0.003). In plain terms: **when quit rates drop by the same 1 percentage point, discrimination charges respond about 2.6 times more strongly in non-RTW states.**

Why? In RTW states, mandatory union membership is banned, which makes organizing structurally harder. The "can't leave, so organize" mechanism requires that organizing be a viable path — and RTW narrows that path. This is the sturdiest finding in the project.

> **Practitioner note:** if your HR/ER team covers workplaces in both RTW and non-RTW states, the same national quit-rate indicator deserves roughly twice the weight for your non-RTW locations.

### Finding 3 — The Decisive Case: Weakest in the South

<img width="1741" height="1511" alt="h5_southern_states" src="figures/h5_southern_states.png" />

If Right-to-Work is the fault line, then the effect should be weakest wherever RTW is most concentrated. The test case is the **U.S. South** — a region dense with manufacturing, automotive, and logistics operations, and strategically critical for labor relations.

Of the 17 Southern jurisdictions (16 states plus DC), **14 are RTW** (only Maryland, Delaware, and DC are not). And as predicted, **the South is where this effect is weakest.**

| Group | States showing the pattern | Average effect |
|-------|------------------|----------------|
| **17 Southern jurisdictions (16 states + DC)** | 11 (65%) | **−0.061** (weak) |
| 36 non-Southern jurisdictions | 30 (83%) | **−0.145** (more than double) |

The South's average effect is less than half the rest of the country's — confirming the RTW finding at the regional level.

The interesting exception is **Maryland**: Southern, but non-RTW, and its effect is the strongest in the South (−0.224, just ahead of Kentucky at −0.223) — exactly matching the pattern of non-RTW states elsewhere. That's a clue the weakness is about "being RTW," not "being Southern."

> **For Southeast practitioners:** operations in Texas, Florida, North Carolina, Tennessee, Kentucky, and Virginia still respond meaningfully to national quit-rate shifts. In Alabama, Georgia, Arkansas, Louisiana, Mississippi, and West Virginia, national macro indicators carry much less signal — *local* indicators (industry-specific organizing activity, individual employer practices) are far more informative there.

### Finding 4 — Which Workplaces: Small-to-Medium Are Most Sensitive

<img width="1848" height="1153" alt="h3_workplace_size" src="figures/h3_workplace_size.png" />

Split by establishment size, an intriguing **inverted-U pattern** emerges — the effect peaks in the **middle**, not at either extreme.

| Workplace size | Effect (r) |
|-------------|---------------|
| Micro (≤20 employees) | −0.337 |
| **Small (21–100)** | **−0.491** (strongest) |
| **Medium (101–500)** | **−0.515** (strongest) |
| Large (501–2,000) | −0.324 |
| Very Large (>2,000) | −0.266 |

Why does the middle react most? These interpretations weren't directly tested, but they're plausible: very small workplaces offer no anonymity, so fear of retaliation suppresses filing; very large workplaces already have HR and union channels that absorb conflict before it becomes a formal charge; and small-to-medium workplaces are the organizing "sweet spot" where an NLRB charge is the natural next step. (This is a hypothesis drawn from the pattern — what's certain is the inverted-U itself.)

> **Practitioner note:** organizations running locations of roughly 100–500 employees should treat the national quit-rate signal as most actionable.

### Finding 5 — How Cases End: With Somewhere to Go, Employees Push Further

<img width="1863" height="1195" alt="h4_case_outcomes" src="figures/h4_case_outcomes.png" />

Finally, does the labor market shape not just *whether* charges get filed, but *how they end*? Analyzing 50,727 closed discrimination cases filed December 2013 – September 2025 (the months with quits data):

| Case outcome | When the labor market is tight |
|-------------|---------------------|
| **Settlement (favors the worker)** | **Rises** ↑ |
| Withdrawal (usually unfavorable to the worker) | Falls slightly ↓ (not statistically clear, p = 0.14) |
| Dismissal (no merit found) | No change |

**When the labor market tightens, more cases end in settlement.** An employee with somewhere else to go has bargaining power — and pushes the case through rather than dropping it. This matches the hypothesis exactly: Exit options make Voice stronger.

> **But this effect is small.** Labor-market conditions explain only about 4% of the variation in settlement rates (r = +0.205, p = 0.014). It's a signal, not a dominant driver. This analysis also faces a timing issue (an average of about 8 months passes between filing and closure), so we ran additional checks: the settlement result keeps its direction when quits are measured at closure (+0.164) but sits right at the significance line there (p = 0.051) and disappears at the midpoint (+0.019). Treat the settlement result as suggestive, and the withdrawal result as unsupported. (See the timing robustness section in the technical appendix.)

---

## Limitations and Future Work

This analysis has honest limitations worth knowing before applying it to real decisions.

- **On the "isn't this just a recession effect?" objection.** Labor-market weakness moving together with discrimination charges admits two readings — (1) employees who can't exit switch to voice (this project's hypothesis), or (2) a downturn simply drags both at once (fewer quits + more charges). Two defenses address this. **First,** if it were purely a macro-economic effect, a recession hits every state alike, so RTW and non-RTW states should look the same — yet the effect is clearly stronger in non-RTW states (Finding 2). **Second,** the RTW regression already includes the unemployment rate as a control variable, so the quit-rate effect measured here is a net effect that survives holding unemployment fixed — not something reducible to unemployment swings. Had this been a pure recession effect, the quit-rate coefficient should have vanished once unemployment was controlled; it did not. **That said,** unemployment does not capture every dimension of a downturn, so a full causal separation of the two readings remains future work.

- **This analysis shows *where* the effect is strong; it does not prove RTW is the *cause*.** RTW and non-RTW states differ systematically — industry mix (RTW states skew manufacturing/logistics), union density, demographics. Those differences could explain part of the pattern.


- **National vs. state labor-market signals.** This analysis links the *national* quit rate to *state-level* outcomes, because state-level quit data only exists from 2021 — too short for a 12-year analysis. State differences may therefore mix "different responses to the national signal" with "how decoupled each state's labor market is from the national one."

- **Reversed-direction states are mostly noise.** A few states (Wyoming, the Virgin Islands, and others) show the opposite pattern, but their case counts are tiny (Wyoming: 197 cases in the analysis window), making it impossible to distinguish a real reverse effect from chance. They're excluded from interpretation.

---

## Prior and Companion Projects

This project is part of a three-part research program:

1. **Main: National Exit-Voice analysis** — establishes the national pattern (r = −0.556 on the current data). *Does the mechanism operate?* → Yes. This national correlation can be reproduced from files in this repository: sum the monthly 8(a)(3) discrimination charges and all CA charges across jurisdictions in `state_month_panel.csv`, take the discrimination share, and correlate it with the national quits rate in `JTSQUR.csv` (December 2013 – September 2025, 142 months).
2. **This project: Geographic, policy, and size analysis** — *Where and under what conditions is it strongest?* → Non-RTW states, small-to-medium workplaces; weak in the South.
3. **Companion: The Discharge Signal** — *Which form of discrimination drives the effect?* → Discharge (termination), the single strongest signal in the program (r = −0.621). Its code is not yet public on GitHub.

---

## Technical Appendix

Full methodology — statistical tests, robustness checks, multiple-testing corrections — is summarized here; the analysis scripts contain complete detail.

- **Data:** NLRB Cases & Decisions, 267,170 cases (CA/CB/RC subtypes, January 2013 – September 2025) + FRED national quits rate (JTSQUR) and unemployment rate (UNRATE). Each analysis uses only the valid cases it requires.
- **Valid sub-samples by analysis:** state-level 176,043 cases (within the analysis window, in states with ≥60 months of data; no cases are missing a state identifier) / workplace size 190,043 (valid employee count 1–500,000) / case outcomes 50,727 (closed discrimination cases filed within the analysis window) / Southern subset 46,353.
- **Southern definition (U.S. Census Bureau South Region — 16 states + DC, 17 jurisdictions):** 14 RTW (AL, AR, FL, GA, KY, LA, MS, NC, OK, SC, TN, TX, VA, WV) + 3 non-RTW (DC, DE, MD).
- **Methods:** monthly time-series correlations plus interaction regression with Newey-West (HAC) standard errors to handle autocorrelation. The RTW interaction coefficient is β = +3.75 (SE 1.24, p = 0.003); non-RTW slope −6.08, RTW slope −2.33.
- **Case-outcome timing robustness:** because cases take a mean of 8.4 months (median 3.4) from filing to closure, outcome correlations were re-run under three timing specifications (quits at filing, at closure, at midpoint). The settlement result is only partly robust (+0.206 filing, p = 0.014 / +0.164 closure, p = 0.051 / +0.019 midpoint) and is reported as suggestive; the withdrawal result is not robust (−0.127 filing / +0.051 closure). A dismissal-at-closure pattern (−0.254, p = 0.002) appears only under the closure specification and is flagged as exploratory.
- **Effect sizes:** the settlement correlation (r = +0.205) corresponds to R² ≈ 0.04 — statistically significant at filing but small.
- **Multiple testing:** this project runs roughly 80 statistical tests, on top of ~105 in the main project and ~25 in the Discharge project (~210 combined). Under strict Bonferroni correction (p < 0.00024), the confirmatory findings survive: top state effects (CA, PA, NY all p < 10⁻⁴) and workplace-size effects (all p < 0.005); the RTW interaction (p = 0.003) passes FDR but not strict Bonferroni. Settlement, withdrawal, and marginal state correlations are treated as exploratory. The headline narrative rests on the confirmatory findings only.

### Repository structure

All files sit in the repository root, except the six charts in `figures/`.

```
.
├── README.md
├── CITATION.cff
├── 01_geo_analysis.py                    # Findings 1-5 + timing robustness
├── 02_visualizations.py                  # 6 charts
├── figures/                              # the 6 charts shown in this README
├── JTSQUR.csv                            # FRED national quits rate
├── UNRATE.csv                            # FRED unemployment rate
├── state_month_panel.csv                 # state-month panel built by script 01
├── state_correlations.csv                # result table, Finding 1
├── rtw_interaction.csv                   # result table, Finding 2
├── southern_states.csv                   # result table, Finding 3
├── workplace_size_heterogeneity.csv      # result table, Finding 4
├── case_outcome_heterogeneity.csv        # result table, Finding 5
└── case_outcome_timing_robustness.csv    # result table, timing robustness
```

### Reproducing the analysis

**Redraw the six charts** from the result tables included here:

```bash
git clone https://github.com/yechansota/NLRB-EXIT-VOICE-GEO.git
cd NLRB-EXIT-VOICE-GEO
pip install pandas numpy scipy statsmodels matplotlib
python 02_visualizations.py --results-dir . --figures-dir figures
```

**Rerun the full analysis.** Script 01 needs the case-level NLRB file `combined_panel.csv` (267,170 cases, CA/CB/RC, January 2013 – September 2025), which is not included in this repository. Build it from NLRB case search exports with `01_data_cleansing.py` in the companion repository [NLRB Case Analysis 2013–2025](https://github.com/yechansota/NLRB_Case_Analysis-2013-2025), then run:

```bash
mkdir -p data/raw data/processed results figures
gzip -c /path/to/combined_panel.csv > data/raw/combined_panel.csv.gz
cp JTSQUR.csv UNRATE.csv data/raw/
python 01_geo_analysis.py --data-dir data --results-dir results
python 02_visualizations.py --results-dir results --figures-dir figures
```

### References (cited sources)

| Cited content | Source |
|---------------|--------|
| Exit-Voice framework (Hirschman, 1970) | [Harvard University Press book page](https://www.hup.harvard.edu/books/9780674276604) |
| NLRA Section 8(a)(3) — anti-union discrimination | [NLRB official explainer](https://www.nlrb.gov/about-nlrb/rights-we-protect/the-law/discriminating-against-employees-because-of-their-union) |
| Statutory text (29 U.S.C. § 158) | [Cornell Law LII](https://www.law.cornell.edu/uscode/text/29/158) |
| Right-to-Work state list and legislation | [NCSL Right-to-Work Resources](https://www.ncsl.org/labor-and-employment/right-to-work-resources) |
| U.S. Census regions (South Region definition) | [Census Bureau regions map (PDF)](https://www2.census.gov/geo/pdfs/maps-data/maps/reference/us_regdiv.pdf) |

### Data sources

| Source | Publisher | Access |
|--------|-----------|--------|
| NLRB Cases & Decisions | NLRB | [nlrb.gov/search/case](https://www.nlrb.gov/search/case) |
| Quits Rate (JTSQUR) | FRED | [fred.stlouisfed.org/series/JTSQUR](https://fred.stlouisfed.org/series/JTSQUR) |
| Unemployment Rate (UNRATE) | FRED | [fred.stlouisfed.org/series/UNRATE](https://fred.stlouisfed.org/series/UNRATE) |

---

## License

Analysis code released under the MIT License. Underlying NLRB data is U.S. government public domain.
