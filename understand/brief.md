# Replication Brief: The Cost Utility of Rhythm Control Treatment Sequences in Patients with Atrial Fibrillation

## Metadata
- **Authors:** Simone Huygens (Dutch Health Care Institute, Diemen), Matthijs Versteegh (Dutch Health Care Institute, Diemen), Martin Hemels (Rijnstate Hospital, Arnhem; Radboud University Medical Center, Nijmegen), Dominik Linz (Maastricht University Medical Center, Maastricht), Michiel Rienstra (University Medical Center Groningen, Groningen), Sing-Chien Yap (Erasmus University Medical Center, Rotterdam)
- **Journal:** PharmacoEconomics, 2026
- **DOI:** 10.1007/s40273-026-01604-5
- **Field:** Health Economics / Health Technology Assessment / Cardiology

## Summary
This study develops an open-source individual state-transition model to estimate the lifetime cost-effectiveness of 64 rhythm control treatment sequences (combining anti-arrhythmic drugs [AADs] and catheter ablation [CA]) for patients with symptomatic atrial fibrillation (AF) in the Netherlands. The model integrates Dutch health insurance claims data (n=24,286 CA patients) with meta-analysis RCT data. The key finding is that treatment sequences including CA are cost-effective compared to AAD-only strategies, with the most cost-effective sequence being CA-AAD-AAD-CA-CA-CA (first-line CA, then AADs for recurrences, then up to three repeat ablations).

**Confidence: HIGH**

## Research Questions
1. Is catheter ablation cost-effective compared with anti-arrhythmic drugs as a rhythm control strategy for patients with symptomatic AF in the Netherlands? [p.1, Abstract]
2. What is the optimal position of CA in the treatment sequence (i.e., which line of treatment)? [p.1, Introduction]
3. What is the maximum number of CAs per patient that remains cost-effective? [p.1, Abstract]
4. What is the most cost-effective complete 6-line rhythm control treatment sequence? [p.3, Methods]
5. When first-line CA is not feasible, what is the most cost-effective sequence starting with AADs? [p.7, Results 3.5]

**Confidence: HIGH**

## Data Sources

### Source 1: Dutch Health Insurance Claims Data
- **Name:** Health insurers claims database (all patients who underwent first CA for AF in the Netherlands, 2017-2023)
- **URL:** Not publicly available (proprietary health insurance data)
- **Coverage:** 2017-2023, Netherlands, all CA patients
- **Format:** Administrative claims records
- **Variables provided:** Time to AF recurrence events (re-ablation, cardioversion, His-bundle ablation, endoscopic MAZE, new amiodarone prescription), healthcare costs for patients with/without AF symptoms
- **Access:** RESTRICTED — not publicly available despite open-source model code [p.8, Strengths]
- **Key statistics:** n=24,286 patients; mean follow-up 2.6 years (SD 2.0, range 0-7, median 2.1); 85% received AADs before CA [p.3]

### Source 2: Meta-analysis of RCTs (Cochrane Netherlands)
- **Name:** Systematic literature review and meta-analysis of RCTs comparing class I/III AADs to CA [reference 4]
- **URL:** Published meta-analysis (reference [4] in paper)
- **Coverage:** Multiple RCTs of AAD vs CA
- **Format:** Published pooled effect estimates
- **Variables provided:** Relative risks of AF recurrence (AAD vs CA) stratified by treatment exposure status; probability of freedom from AF symptoms after 6 months; probability of AAD discontinuation due to side effects [p.3, Table 1]
- **Access:** PUBLIC (published literature)

### Source 3: Dutch Heart Registration (NHR)
- **Name:** Netherlands Heart Registration
- **URL:** Not specified
- **Coverage:** >30,000 patients who had CA between 2013 and 2020 [p.3]
- **Format:** Registry data
- **Variables provided:** Patient characteristics (age, sex, AF type, ablation methods), complication rates (2023 data), 30-day mortality, 1-year re-ablation rates [p.3, p.4]
- **Access:** RESTRICTED (registry data)

### Source 4: AVATAR-AF Trial
- **Name:** AVATAR-AF trial patient-level data
- **URL:** Published trial [reference 22]
- **Coverage:** Patients with paroxysmal AF
- **Format:** Patient-level EQ-5D-5L data
- **Variables provided:** Utility decrement for AF symptoms (0.068) estimated via GLM with Dutch EQ-5D-5L tariff [p.5]
- **Access:** RESTRICTED (patient-level trial data)

### Source 5: Statistics Netherlands (CBS) Mortality Data
- **Name:** Dutch general population mortality rates (2019)
- **URL:** Publicly available from CBS
- **Coverage:** Age- and sex-specific mortality rates, 2019 (pre-COVID)
- **Format:** Life tables
- **Variables provided:** Background mortality rates [p.4]
- **Access:** PUBLIC

### Source 6: PAID 3.0 Tool
- **Name:** Practical Application to Include Disease costs (PAID) version 3.0
- **URL:** Reference [21]
- **Coverage:** Netherlands
- **Format:** Age- and sex-specific future medical cost estimates
- **Variables provided:** Future medical costs unrelated to AF [p.5]
- **Access:** PUBLIC (published tool)

### Source 7: Open-Source Model Code
- **Name:** AF rhythm control cost-effectiveness model (R code)
- **URL:** https://github.com/simonehuygens/AF-rhythmcontrol.git
- **Coverage:** Full model implementation
- **Format:** R scripts (R 4.1.1, RStudio 2024.12.1)
- **Variables provided:** Complete model logic, DARTH framework adaptation [p.5]
- **Access:** PUBLIC

**Confidence: HIGH** — Data sources are well-documented; however, the primary claims data is restricted, which is a major reproducibility constraint.

## Preprocessing
1. **Extract KM curves from health insurance claims data** — Identify AF recurrence events after 90-day blanking period (re-ablation, cardioversion, His-bundle ablation, MAZE, new amiodarone). Censor patients without events or who died. Produce separate KM curves for 1st, 2nd, and 3rd+ CA. → Kaplan-Meier survival curves [p.3]
2. **Fit parametric distributions to KM curves** — Test multiple parametric distributions (exponential, Weibull, log-normal, log-logistic, Gompertz, Royston-Parmar splines). Select best fit by AIC/BIC. Best fit: Royston-Parmar splines for 1st and 2nd CA, log-normal for 3rd+ CA. → Parametric survival functions for long-term extrapolation [p.3-4]
3. **Convert survival probabilities to transition probabilities** — Convert per-period 'survival' (freedom from recurrence) to per-cycle (6-month) transition probabilities for use in the state-transition model. → Per-cycle AF recurrence transition probabilities after CA [p.4]
4. **Estimate AAD recurrence probabilities** — Multiply CA transition probabilities by the relative risk (RR) of AAD vs CA from the meta-analysis, stratified by exposure status (naive, AAD-exposed, CA-exposed). → Per-cycle AF recurrence transition probabilities for AAD [p.4]
5. **Calculate weighted average RR for AAD-exposed** — Combine paroxysmal (RR=2.32) and persistent (RR=1.62) AF RRs using log transformation weighted by registry distribution (71.4% paroxysmal, 28.6% persistent). → Weighted RR=2.09 [p.3, Table 1]
6. **Extract healthcare cost differentials** — From claims data, calculate mean additional costs of having AF symptoms vs symptom-free (2021 data). Adjust all costs to 2024 euros. → €979 per 6-month cycle for AF symptoms [p.5]
7. **Extract utility values** — GLM on AVATAR-AF patient-level data (EQ-5D-5L with Dutch tariff). Covariates: AF symptoms, treatment type, baseline utility. → Utility decrement of 0.068 for AF symptoms [p.5]
8. **Prepare age/sex-specific mortality tables** — Use 2019 Dutch general population mortality, apply AF excess mortality HR of 2.01. → Age/sex-specific mortality probabilities per cycle [p.4]

[AMBIGUOUS: The exact implementation of the Royston-Parmar splines (number of knots, knot placement) is not specified in the main text — likely documented in ESM Tables 6-11]

[AMBIGUOUS: Exactly how the 6-month initial treatment success probabilities from the meta-analysis are applied in the first cycle is not fully detailed in the main text]

**Confidence: MEDIUM** — The preprocessing logic is clear conceptually but several parametric details are in the ESM, not the main paper.

## Methods

### Method 1: Individual State-Transition Model (Microsimulation)
- **Name:** Individual-based state-transition model
- **Type:** Microsimulation / individual patient simulation
- **Inputs:** Patient characteristics (age 61.46, 32.52% female, 71.4% paroxysmal AF), treatment sequence (6 lines, each AAD or CA), transition probabilities (AF recurrence after CA from parametric survival, AAD via RR multiplication), mortality (Dutch 2019 background + AF HR 2.01), complication/discontinuation probabilities, costs, utilities
- **Parameters:**
  - Cycle length: 6 months [p.5]
  - Time horizon: Lifetime [p.5]
  - Within-cycle correction: Simpson's 1/3 rule [p.5]
  - Treatment lines: 6 maximum (after which patients remain in AF symptoms state) [p.5]
  - Total treatment sequences: 64 (2^6 combinations of AAD/CA per line) [p.5]
  - Cost discount rate: 3% per year [p.5]
  - Effect discount rate: 1.5% per year [p.5]
  - Cost-per-QALY threshold: €20,000 [p.5]
  - Deterministic cohort: 50,000 patients [p.5]
  - PSA: 1000 runs x 5000 patients [p.5]
- **Training:** Not applicable — this is a simulation model, not a fitted/trained model
- **Software:** R 4.1.1, RStudio 2024.12.1, adapted from DARTH individual-based state-transition framework [p.5]

### Method 2: Parametric Survival Analysis
- **Name:** Parametric survival extrapolation of KM curves
- **Type:** Survival analysis / parametric curve fitting
- **Inputs:** KM curves from health insurance claims data (1st, 2nd, 3rd+ CA)
- **Parameters:**
  - Distributions tested: Multiple (standard + Royston-Parmar splines)
  - Best fit 1st CA: Royston-Parmar splines [p.3-4]
  - Best fit 2nd CA: Royston-Parmar splines [p.3-4]
  - Best fit 3rd+ CA: Log-normal [p.3-4]
  - Selection criteria: Lowest AIC and BIC [p.3-4]
  - Blanking period: 90 days excluded from fitting [p.3]

### Method 3: Fully Incremental Cost-Effectiveness Analysis
- **Name:** Fully incremental analysis
- **Type:** Health economic evaluation
- **Inputs:** Mean societal costs and QALYs from PSA for all 64 sequences
- **Parameters:**
  - Sequences ranked by cost
  - Extended dominance elimination applied
  - ICERs calculated sequentially
  - Threshold: €20,000/QALY
  - Metric: Incremental Net Health Benefit (NHB = delta_QALYs - delta_Costs/Threshold) [p.6]

### Method 4: Probabilistic Sensitivity Analysis (PSA)
- **Name:** Probabilistic sensitivity analysis
- **Type:** Monte Carlo simulation for parameter uncertainty
- **Inputs:** All model parameters with distributions (Table 21 of ESM)
- **Parameters:**
  - 1000 model runs [p.5]
  - 5000 patients per run [p.5]
  - All parameters varied simultaneously [p.5]
  - AF recurrence rates varied independently for 1st, 2nd, 3rd+ CA [p.5]

**Confidence: HIGH** — Methods are well-described and the code is open-source.

## Evaluation
- **Metrics:**
  - Quality-Adjusted Life-Years (QALYs) — discounted at 1.5%/year
  - Societal costs (euros 2024) — discounted at 3%/year
  - Incremental Cost-Effectiveness Ratio (ICER = delta_costs / delta_QALYs)
  - Incremental Net Health Benefit (NHB = delta_QALYs - delta_costs / 20,000)
  - Proportion symptom-free over lifetime
  - Mean time to AF recurrence
  - Life expectancy (discounted and undiscounted)
- **Baselines:** AAD-only sequences (all 6 lines AAD) serve as the reference for CA-containing sequences
- **Validation:**
  - Internal: AdViSHE checklist [p.7]
  - Technical: TECHVER checklist by external scientific group [p.7]
  - External: Compared 1-year re-ablation rate with Dutch Heart Registration (model: 11.1% vs NHR: 13.8%) [p.7]
  - 5 scenario analyses plus multi-state competing risks scenario [p.6]
- **Thresholds:** €20,000 per QALY (Dutch standard based on proportional shortfall) [p.5]

**Confidence: HIGH**

## Results → Conclusions Chain

### Conclusion 1: CA-containing sequences are cost-effective vs AAD-only
- **Conclusion:** All treatment sequences including at least one CA are cost-effective compared with AAD-only sequences, regardless of CA timing. [p.6]
- **Evidence:** All CA sequences had positive incremental NHB (Tables 22-24 of ESM). 99.9% of PSA iterations showed CA-first sequences dominate AAD-first (more QALYs, lower costs) (Fig. 3). [p.7]
- **Strength:** Definitive

### Conclusion 2: First-line CA is superior to first-line AAD
- **Conclusion:** Starting with CA produces better outcomes (more QALYs, lower costs) than starting with AADs. [p.7]
- **Evidence:** CA-first: 51.6% lifetime symptom-free vs 6.9% for AAD-first; mean recurrence time 10.6 vs 2.4 years; costs €198,112 vs €204,748; QALYs 12.51 vs 12.44. 99.9% certainty from PSA (Fig. 3). [p.7]
- **Strength:** Definitive

### Conclusion 3: CA-AAD-AAD-CA-CA-CA is the most cost-effective sequence overall
- **Conclusion:** The optimal strategy starts with CA, manages recurrences with AADs, then uses repeat ablations (max 3 CAs total). [p.7]
- **Evidence:** Fully incremental analysis (Table 4): ICER of CA-AAD-AAD-CA-CA-CA vs CA-AAD-AAD-AAD-CA-CA = €13,721/QALY (below threshold). 97.5% certainty from PSA (Fig. 4). [p.7]
- **Strength:** Definitive

### Conclusion 4: AAD-AAD-AAD-CA-CA-CA is the best AAD-first sequence
- **Conclusion:** When first-line CA is not feasible, delaying CA to later lines (after trying AADs first) is more cost-effective than using CA second-line. [p.7-8]
- **Evidence:** Fully incremental analysis (Table 5): AAD-AAD-AAD-CA-CA-CA has ICER of €10,515/QALY vs AAD-AAD-AAD-AAD-AAD-CA. 91.4% certainty from PSA (Fig. 5). [p.7-8]
- **Strength:** Definitive

### Conclusion 5: Treatment sequences do not affect total life expectancy
- **Conclusion:** Choice of rhythm control strategy affects quality-adjusted survival but not total life expectancy. [p.6]
- **Evidence:** Mean discounted remaining life expectancy was 14.78 years (undiscounted 17.60 years) across all sequences. [p.6]
- **Strength:** Definitive

### Conclusion 6: Scenario analyses confirm robustness
- **Conclusion:** Results are robust to alternative assumptions about cardioversion counting, AAD exposure status, AF type, utility values, and competing risks. [p.8]
- **Evidence:** Scenarios 1-5 and multi-state model all confirmed main findings. [p.8]
- **Strength:** Suggestive (scenarios tested limited parameter space)

**Confidence: HIGH**

## Assumptions

- **A1:** No difference between types of AADs or CA energy sources
  - **Default:** Treat AADs and CA each as a single class
  - **Risk:** LOW — supported by NICE network meta-analysis [p.8] and RCT design [p.8]

- **A2:** AAD side effects only matter if they cause discontinuation
  - **Default:** Non-discontinuation side effects have no impact on QoL or costs
  - **Risk:** LOW [p.4]

- **A3:** No stroke risk difference between AAD and CA
  - **Default:** Stroke risk equal between arms (excluded from model)
  - **Risk:** MEDIUM — other CE models include stroke risk reduction for CA; exclusion is conservative for CA [p.8-9]

- **A4:** After 6 failed treatment lines, patients remain in AF symptoms state permanently
  - **Default:** No further treatment attempts
  - **Risk:** LOW — very few patients reach line 6 [p.5]

- **A5:** Utility decrement from AF symptoms same for paroxysmal and persistent AF
  - **Default:** Use 0.068 for all AF types
  - **Risk:** LOW — supported by literature [p.5]

- **A6:** Complication disutility is 0.1 for 1 month for all three CA complications
  - **Default:** Same disutility for cardiac tamponade, phrenic nerve paralysis, vascular complications
  - **Risk:** LOW — consistent with other CE studies [p.5]

- **A7:** Background mortality based on 2019 data (pre-COVID)
  - **Default:** Use 2019 Dutch life tables
  - **Risk:** LOW [p.4]

- **A8:** Every cardioversion indicates AF symptom recurrence warranting treatment switch
  - **Default:** Each cardioversion triggers transition to next treatment line
  - **Risk:** MEDIUM — may overestimate recurrence; scenario 1 tests alternative [p.10]

- **A9:** Health insurance claims population characteristics match Dutch Heart Registration
  - **Default:** Apply NHR characteristics (71.4% paroxysmal, age 61.4, 33% female) to claims population
  - **Risk:** MEDIUM — cannot verify directly as claims data lacks patient characteristics [p.9-10]

- **A10:** "Pace and ablate" strategy (His-bundle ablation) not explicitly modeled
  - **Default:** Omitted to prevent counter-intuitive results favoring less effective treatments
  - **Risk:** LOW — rates are small (1.0% to 8.3%) [p.10]

- **A11:** KM curves for 3rd, 4th, and 5th CA are pooled together
  - **Default:** Use single survival curve for all 3rd+ CAs
  - **Risk:** LOW — justified by overlapping KM curves (ESM Fig. 1) [p.3]

- **A12:** No informal care costs during CA recovery
  - **Default:** Zero informal care post-CA
  - **Risk:** LOW — productivity costs are included [p.10]

**Confidence: HIGH**

## Reproducibility Flags

- **Ambiguities:**
  - Exact Royston-Parmar spline specifications (knot count, placement) are in ESM only [p.3-4]
  - How the 6-month initial treatment success probability is applied in cycle 1 vs ongoing recurrence risk is not fully detailed [p.3]
  - The exact method for within-cycle correction using Simpson's 1/3 rule in an individual simulation context [p.5]
  - How the weighted average RR for mixed paroxysmal/persistent (2.09) was calculated via log transformation [Table 1 footnote]

- **Missing details:**
  - ESM Tables 2-4 (success probabilities by treatment line) — critical model inputs not in main text
  - ESM Table 21 (complete parameter overview with distributions for PSA) — needed for full replication
  - ESM Tables 6-11 (parametric distribution fit statistics) — needed for survival extrapolation
  - Age- and sex-specific utility values for general population (ESM Table 20)
  - Age- and sex-specific future medical costs from PAID 3.0 (ESM Table 21)
  - Informal care and productivity cost inputs (ESM Table 21)
  - Exact implementation of how patients transition between health states in cycle 1 vs subsequent cycles

- **Domain knowledge required:**
  - Health economic modeling conventions (Simpson's 1/3 rule, half-cycle correction)
  - Parametric survival analysis (Royston-Parmar splines)
  - Interpretation of fully incremental analysis with extended dominance
  - Dutch healthcare cost conventions (DBC system, inflation adjustment to 2024)

- **Data quirks:**
  - Primary claims data (n=24,286) is NOT publicly available despite open-source code [p.8]
  - 85% of patients in claims data had prior AAD exposure, so "first CA" in claims data is rarely truly first-line [p.3, p.10]
  - Cardioversion as proxy for AF recurrence may overestimate true recurrence [p.10]
  - 1-year re-ablation rate discrepancy between model (11.1%) and NHR (13.8%) partly due to NHR counting planned but unexecuted procedures [p.7]

**Confidence: HIGH**

## Risk Assessment
**Overall reproducibility: MEDIUM-HIGH**

The model code is open-source (GitHub), the methodology is thoroughly documented, and the paper provides extensive numerical results. The main barrier to full replication is that the primary data source (health insurance claims, n=24,286) is restricted and cannot be accessed. However, the model structure, all parameter values from the main text and key results tables, and the R code itself are available. A replication can reproduce the simulation model using published parameter values (including those from the ESM) and verify the cost-effectiveness calculations. The open-source code is the strongest reproducibility asset; the restricted underlying data is the primary limitation.
