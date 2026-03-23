# Metadata
- **Title:** The Cost Utility of Rhythm Control Treatment Sequences in Patients with Atrial Fibrillation: Anti-arrhythmic Drugs Versus Catheter Ablation
- **Authors:** Simone Huygens, Matthijs Versteegh, Martin Hemels, Dominik Linz, Michiel Rienstra, Sing-Chien Yap
- **Journal:** PharmacoEconomics
- **DOI:** https://doi.org/10.1007/s40273-026-01604-5
- **Year:** 2026 (Published online: 21 March 2026)
- **Affiliations:**
    1. Dutch Health Care Institute, Diemen, The Netherlands
    2. Rijnstate Hospital, Arnhem, The Netherlands
    3. Radboud University Medical Center, Nijmegen, The Netherlands
    4. Maastricht University Medical Center, Maastricht, The Netherlands
    5. Erasmus University Medical Center, Rotterdam, The Netherlands
    6. University Medical Center Groningen, Groningen, The Netherlands

# Abstract
**Background and Objective** Despite evidence on the cost effectiveness of catheter ablation (CA) as a rhythm control strategy in patients with atrial fibrillation, CAs form a substantial share of medical resource consumption, raising questions about optimal timing and maximum CAs per patient. This study addresses these questions using a newly developed open source model integrating observational and clinical trial data. The objective was to estimate the cost effectiveness of rhythm control strategies including anti-arrhythmic drugs (AADs) and/or CA in different sequences from a societal perspective in the Netherlands.

**Methods** Time to atrial fibrillation symptom recurrence after a CA was estimated using parametric survival functions estimated on health insurance data (n = 24,286). Relative efficacy of CAs versus AADs was derived from meta-analyses, accounting for previous treatment exposure. Six treatment lines were modeled, incorporating AADs and CAs as rhythm control strategies. Medical and societal costs were included and the model had a lifetime time horizon. Model results were generated in 2024 Euros using Dutch input data with a cost-per-quality-adjusted life-year threshold of €20,000. For the probabilistic sensitivity analyses, we simultaneously varied all parameters across 1000 model runs with 5000 patients each.

**Results** Treatment sequences including at least one CA were cost effective compared with only AADs. Catheter ablation costs are counterbalanced by reduced medical resource consumption in the years following CA. 51.6% of patients with first-line CA remain symptom free over a lifetime versus 6.9% with AADs. The most cost-effective strategy starts with CA, manages atrial fibrillation recurrences with AADs, and uses a maximum of three repeat ablations.

**Conclusions** Our model suggests that rhythm control with at least one CA is cost effective compared with only AADs in patients with atrial fibrillation requiring rhythm control. Within shared decision making, first-line CA, followed by AADs to manage atrial fibrillation recurrences, with a maximum of three repeat ablations, represents the most cost-effective strategy for patients with symptomatic atrial fibrillation requiring rhythm control.

# Full Text

## 1 Introduction
Atrial fibrillation (AF) is the most common cardiac arrhythmia among adults [1]. Treatment of AF-related symptoms consists of rate and/or rhythm control [2]. Rhythm control strategies attempt to restore sinus rhythm [2]. In general, the following factors favor rhythm control strategies: younger patients, first AF episode or short history of AF, tachycardia-mediated cardiomyopathy, normal-to-moderate increased left atrial dilatation, limited comorbidities/heart disease, difficulties to achieve rate control, and patient preference [3]. Two commonly used rhythm control strategies are anti-arrhythmic drugs (AADs) and catheter ablation (CA). According to the European and Dutch guidelines, CA is a first-line option in rhythm control strategy in patients with paroxysmal AF after shared decision making, and may also be considered in those with persistent AF [3]. There is evidence that CA is more effective than AAD, both as a first treatment but also in later treatment lines after failed AAD use [4, 5]. Rate control strategies may be sufficient in patients who have minor or mild complaints of AF, have AF as a result of a reversible cause, who are unlikely to benefit from sinus rhythm restoration, such as elderly sedentary patients, and in those in whom rhythm control is difficult to achieve (e.g., long-standing persistent AF, multimorbidity) [2].

Early use of CA in the treatment pathway has been scrutinized by payers and centralized reimbursement authorities. Approximately 150,000 patients in the Netherlands visited hospitals for AF-related complaints in 2021 resulting in associated costs of €219 million. While only 5618 of these patients (3.7%) received CA, this treatment accounted for a notably large share of total AF expenditures (€71 million, 32%). This raises the question if these costs are balanced by the benefit of CA. This question has been widely researched, generally resulting in a positive assessment of the cost effectiveness of CA relative to AADs [6–12]. While providing relevant insights, these standard frameworks do not address some of the main concerns regarding CA. First, the previous studies only use data from clinical trials to populate the cost-effectiveness models, which may not convince stakeholders that are concerned whether the efficacy as observed in trials translates directly to benefits in the real world. Second, the structure of these models cannot identify the optimal position of CA in the treatment algorithm.

In this study, we present an open-source model that address these concerns by estimating the cost effectiveness of rhythm control strategies that are currently included in the Dutch and European clinical guidelines for AF management. The model is populated with data for the Netherlands but is adaptable to other countries. The model integrates efficacy data from clinical trials with observational health insurance claims data (n = 24,286) that capture the real-world effectiveness and costs of CAs and repeat ablations. We describe the methods of developing the model and the results of the cost-effectiveness analyses and extensive uncertainty analyses.

## 2 Methods
In order to predict the lifetime benefits and costs of different rhythm control treatment sequences, we implemented a variety of clinical input parameters in an novel economic evaluation framework that associates societal costs and health-related quality of life to the clinical pathway that is simulated by the model. The model was developed by health economists (SH, MV) and AF experts who were delegated from the Dutch Society of Cardiology (MH, DL, MR, SY). The methods and reporting of this study conform to Consolidated Health Economic Evaluation Reporting Standards (CHEERS, Electronic Supplementary Material) [13].

### 2.1 Patient Population
The model included Dutch patients with symptomatic AF who were referred to the hospital and were eligible for rhythm control. This means we do not include all patients with symptomatic AF, but only those for whom rhythm control is indicated. These typically include younger patients, those experiencing their first AF episode or with a short history of AF, patients with tachycardia-mediated cardiomyopathy, normal-to-moderate increased left atrial dilatation, minimal comorbidities or heart disease, those with inadequate rate control despite optimal medical therapy, and those with a preference for rhythm control over rate control [3]. The patient and intervention characteristics of our model population were based on the Dutch Heart Registration data that includes over 30,000 patients who had a CA between 2013 and 2020 [14]. The mean age was 61.4 years, 33% of patients were female, 71% had paroxysmal AF, and the most common ablation methods were conventional radiofrequency (50.6%), cryoballoon (36.8%), and phased radiofrequency (12.3%) [14].

### 2.2 Clinical Input Parameters

#### 2.2.1 Treatment Success and Recurrence of AF Symptoms
The relative effectiveness of AAD versus CA was based on a systematic literature review and meta-analysis of randomized controlled trials (RCTs) that compared class I/III AAD to CA (Table 1) [4]. No difference was assumed between AADs or the different CA methods [15]. The probabilities of freedom of AF symptoms after 6 months (i.e., one model cycle) were based on a meta-analysis [4] and healthcare insurance claims data (Tables 2–4 of the ESM). The pooled average patient characteristics of the included RCTs in the meta-analysis were similar to those of the patient population simulated in our model (Table 1 of the ESM).

If freedom of AF symptoms is achieved, patients were exposed to the long-term risk of AF recurrence. The probability and time it takes for AF symptoms to recur following a CA were based on a sample of patients in the Dutch health insurers claims data including all patients who underwent a first CA for AF in the Netherlands in 2017–23 (n = 24,286). Based on the recorded AAD prescriptions in the health insurance claims database before the date of the CA, 85% received one or more class I and/or class III AADs (amiodaron, sotalol, propafenone, and flecainide) before the CA. The mean follow-up after the first CA was 2.6 years (standard deviation 2.0 years, range 0–7 years, median 2.1 years).

Survival methods were applied to estimate unique time to event patterns following a first, second, or third or higher CA. An event was marked as a recurrence of AF symptoms when the following activity was registered after a blanking period of 90 days in the health insurance claims database: re-ablation, cardioversion, His-bundle ablation, endoscopic MAZE-procedure, and a new prescription of amiodarone (as it is unlikely that amiodarone would be prescribed for any other reason than recurrence of AF symptoms in this patient population). A 90-day blanking period was used to exclude early post-procedural events unrelated to true AF recurrence. Patients were censored if they did not experience an event or died within the follow-up period, and Kaplan–Meier curves were fitted to the data. The Kaplan–Meier curves of each individual CA (i.e., first to fifth) showed that the Kaplan–Meier curves of the third, fourth, and fifth CA overlap, which indicates that the time to event is not significantly different after the third, fourth, or fifth CA (Fig. 1 of the ESM). Therefore, we estimated one Kaplan–Meier curve for the third, fourth, and fifth CA together (Fig. 1). The 5-year probability of freedom from recurrence of AF symptoms after the first, second, or third and higher CA was 61.0%, 51.5%, and 45.3%, respectively (Table 5 of the ESM). Table 2 shows the number of patients with recurrence of AF symptoms after the first, second, or third or higher CA.

To forecast long-term recurrence rates beyond the observed period, we fitted several parametric distributions to the Kaplan–Meier curves (excluding the blanking period). The best fitting distribution for the first and second ablation was the Royston-Parmar splines and for the third or more CA log-normal chosen based on the lowest Akaike information criterion and Bayesian information criterion values (Tables 6–11 and Figs. 2–4 of the ESM) and the predicted long-term survival probabilities were deemed plausible by the involved cardiologists.

The probabilities of AF recurrence after CA that are used in the model were derived from the parametric survival functions by converting the ‘survival’ probabilities to per period transition probabilities. To estimate the long-term recurrence risk of AADs, we multiply the transition probabilities derived from the parametric survival functions of CA with the relative risk (RR) of AAD versus CA derived from the meta-analysis (ESM). In other words, the meta-analysis of RCTs showed how much CA performs better than AAD and we know from health insurers claims data how well CA performs in the ‘real world’. We combine these data sources to predict how well AADs would perform in the ‘real world’ by multiplying the transition probabilities of symptoms of AF recurrence after CA with the RR of AAD versus CA.

#### 2.2.2 Complications and Side Effects
Side effects of AADs were only included when they resulted in discontinuation of AADs. It was assumed that other side effects that did not result in discontinuation of AADs were not associated with a relevant impact on quality of life or costs and could therefore be ignored. The meta-analysis resulted in a probability of discontinuation of AADs because of side effects of 12.1% (95% confidence interval [CI] 6.7–20.6) in AAD-naïve patients and 22.5% (95% CI 16.1–30.5) in AAD-exposed patients [4].

If patients discontinued AADs, they moved to the next treatment line.
The Dutch Heart Registration reported on five ablation-related complications. Bleeding and thrombo-embolic complications were not considered as the meta-analysis showed that there were no significant differences in these risks between the treatment arms (AAD vs CA) [4]. For the other three complications, the risks were based on the occurrence rate in the most recent available year (2023) in the Dutch Heart Registration; 0.42% for cardiac tamponade, 0.40% for phrenic nerve paralysis, and 0.65% for vascular complications.

#### 2.2.3 Mortality
The probability of death in the model was based on the age- and sex-specific mortality rates in the Dutch general population in 2019 (to prevent impact of the coronavirus disease 2019 pandemic on mortality rates) increased with the excess mortality hazard ratio of 2.01 for patients with AF based on data from the Framingham Heart Study [16]. Early mortality after CA is not considered in the model because data from the Netherlands Heart Registration showed that the 30-day mortality after CA was 0.05%, which was lower than the crude death rate for persons with a similar age [14].

### 2.3 Model Structure
The clinical data described above is implemented in an individual state transition model to forecast the time spent with and without symptoms under different rhythm control strategies (Fig. 2). The simulation starts with all patients in the health state ‘symptoms of AF’. The rhythm control treatment can be either AAD or CA. When the treatment is successful, patients enter the ‘symptom-free AF’ health state. After this initial treatment success, patients have a time-dependent risk of recurrence of symptoms of AF. When patients have recurrent AF symptoms, they return to the symptoms of AF health state and receive their next rhythm control treatment. Time spent in the symptom of AF health state is associated with a loss in quality of life, an increase in medical resource consumption and informal care, and a decrease in productivity relative to time spent in the symptom-free AF health state. From both the symptoms of AF and symptom-free AF health state, patients have a probability to die, which is based on background mortality of the general population adjusted for the excess mortality risk in patients with AF. Patients who are taking AADs have a probability to discontinue treatment because of side effects. Patients who underwent a CA have a probability to complications. The cycle length of the model is 6 months and the model has a lifetime horizon. Within-cycle correction was performed with the Simpson 1/3 rule [17, 18]. Different sequences with AADs and/or CA were modeled with a maximum of six treatment lines, resulting in 64 treatment sequences. If patients would still have symptoms of AF after these six treatment lines, it is assumed that AF is accepted and patients will remain in the ‘AF symptoms’ health state.

The model was programmed in R 4.1.1 using RStudio 2024.12.1 (RStudio). The code of the disease model was adapted from the individual-based state-transition framework developed by the Decision Analysis in R for Technologies in Health workgroup [19, 20]. The code is publicly available at https://github.com/simonehuygens/AF-rhythmcontrol.git.

### 2.4 Costs
The healthcare costs were based on the health insurers claims data of patients with and without symptoms of AF in 2021 (Fig. 9 of the ESM). The mean additional costs of having AF symptoms were €979 per 6 months, mainly driven by cardiology-related care. The costs for 6 months of AAD use (prescriptions of flecainide, sotalol, propafenone, or amiodarone) were €60. The costs of the Diagnosis Related Group for the CA and the additional costs of the CA (6 months before and 12 months after) that were not included in the DBC costs were €14,836 in total. We estimated age- and sex-specific future medical costs using the Practical Application to Include Disease costs (PAID) version 3.0 [21]. The model also includes informal care and productivity costs. The input values and sources can be found in the Table 21 of the ESM. All costs were adjusted for inflation to 2024.

### 2.5 Health-Related Quality of Life
Health-related quality of life in terms of ‘utilities’ is required for the calculation of quality-adjusted life-years (QALYs). Utilities for AF symptoms were derived from a secondary data analysis using a generalized linear model with the Dutch EQ-5D-5L tariff applied to patient-level data from the AVATAR-AF trial, with AF symptoms, treatment type, and baseline utility as covariates (Tables 18–19 of the ESM) [22]. The model estimated a utility decrement of 0.068 associated with AF symptoms (standard error = 0.023, p = 0.004). The treatment variable had no direct impact on utility, meaning that the benefit is derived through the ability of the treatment to reduce symptoms, not from the treatment itself. All patients in the AVATAR-AF trial had paroxysmal AF; however, other studies suggested no differential impact of symptoms between different types of AF [23–25]. The utility of patients in the model without AF symptoms is based on the average utility in the general population (Table 20 of the ESM) [26]. In the absence of evidence from the literature, we assumed a disutility of 0.1 for a duration of 1 month for patients with cardiac tamponade, phrenicus paralysis, or vascular complications after CA, in line with the assumptions in other cost-effectiveness studies [11, 27].

### 2.6 Analyses
In accordance with Dutch economic guidelines, the analyses were performed from a societal perspective, and effects and costs were discounted with 1.5% and 3%, respectively [28]. In the Netherlands, the cost-effectiveness threshold is based on disease severity using the ‘proportional shortfall’. The applicable cost-per-QALY threshold was €20,000 per QALY (ESM).

We conducted a deterministic analysis, a one-way sensitivity analysis (ESM), and probabilistic sensitivity analyses, and calculated expected value of perfect information (ESM). For the deterministic analysis and one-way sensitivity analysis, a cohort of 50,000 simulated patients provided sufficient model stability (Fig. 10 of the ESM). For the probabilistic sensitivity analyses, we simultaneously varied all parameters across 1000 model runs with 5000 patients each. Table 21 of the ESM provides a complete overview of all parameters with their deterministic values and sampling distributions. Atrial fibrillation recurrence rates were modeled separately for the first, second, and third or higher CA and therefore they were also varied independently in the probabilistic sensitivity analyses.

We reported proportion of patients and average duration per treatment line for all treatment sequences based on the deterministic analysis. We ranked all treatment sequences with at least one CA on incremental net health benefit compared to using only AADs and reported lifetime societal costs and QALYs based on the means in the probabilistic sensitivity analyses. The incremental net health benefit can be calculated as follows: difference in QALYs − (difference in costs/cost-per-QALY threshold). If the incremental net health benefit is above zero, the treatment sequence is cost effective compared with the reference sequences and the higher the incremental net health benefit, the more cost effective the treatment sequence is. The fully incremental analysis was performed on the mean results of the probabilistic sensitivity analyses.

We performed five scenario analyses. In scenario 1, we only counted two cardioversions within 1 year as a proxy for recurrence of AF symptoms in the health insurance claims data, instead of every single cardioversion (Tables 12–16 and Figs. 5–7 of the ESM). In scenario 2, all patients were assumed to be exposed to AAD (rather than treatment naïve) by using AAD-exposed RR and treatment success proportion in line 1. Scenario 3 assumed all patients had paroxysmal AF by excluding persistent AF data. Scenario 4 assumed all patients had persistent AF, using available persistent AF parameters and approximating unavailable parameters via relative proportions of known paroxysmal versus persistent AF data (e.g., the AAD-exposed RR proportion 1.62/2.32 applied to the patients with naïve paroxysmal AF (RR = 1.76), estimated naïve persistent AF RR as 1.23). In scenario 5, AF disutility was varied from 0.01 to 0.2, in 0.01 increments (based on values from other cost-effectiveness studies, outlined in Table 17 of the ESM) and compared incremental QALYs and NHB between two treatment sequences CA-AAD-AAD-CA-CA-CA versus AAD-AAD-AAD-CA-CA-CA.

In the base case, competing risks from death were not accounted for, though death precludes future AF recurrences. A scenario analysis applied a multi-state model incorporating competing risks; 430 patients died and recurrence rates were lower than the base case (Fig. 8 of the ESM). However, transition probabilities to death showed counter-intuitive patterns (higher after the second CA, lower after later CAs), suggesting declining death rates with CA exposure. As these transitions were inappropriate for the model, we instead combined the multi-state recurrence rates with the base-case mortality rates (background mortality plus excess mortality hazard ratio).

### 2.7 Validation
Model validation was conducted and is reported using the ‘Assessment of the Validation Status of Health-Economic decision models’ (AdViSHE) checklist [29]. An external scientific group inspected the technical implementation of the model code using the ‘TECHnical VERification’ (TECHVER) checklist [30]. For external validation, we compared the results of the analyses of the health insurers claims data with the information in the Dutch Heart Registration.

## 3 Results

### 3.1 Patient Population
The characteristics of the simulated patient population in the model are provided in Table 3.

### 3.2 CA Versus AAD
When comparing treatment sequences including at least one CA with sequences only including AAD’s, sequences with at least one CA were cost effective (i.e. had a positive incremental net health benefit), regardless of when CA was performed in the treatment sequence (Tables 22–24, and 29 of the ESM). All treatment sequences with CA generated more QALYs than only AADs. Sequences starting with CA were both more effective and cost saving, while those starting with AAD were more expensive but remained cost effective at a threshold of €20,000 per QALY. The treatment sequences did not have an impact on the total life expectancy (i.e., not corrected for quality of life). The mean discounted remaining life expectancy was 14.78 years, corresponding to an undiscounted remaining life expectancy of 17.60 years after diagnosis at mean age of 61 years.

### 3.3 First-Line CA Versus AAD
Over half of the patients who had CA as a first-line treatment (51.6%) were free of AF symptoms for the rest of their lives versus 6.9% for AAD. The mean time to AF symptom recurrence is also longer with first-line CA than with AAD (10.6 ± 10.1 years vs 2.4 ± 2.5 years after first-line treatment). Treatment sequences with CA in the first line on average had lower lifetime costs than treatment sequences starting with AAD (€198,112, vs €204,748) and more QALYs (12.51 vs 12.44). Thus, first line CA is cost effective compared to first-line AAD. Figure 3 shows the uncertainty in the cost-effectiveness estimates of all 32 sequences that start with AAD versus all 32 sequences that start with CA estimated with probabilistic sensitivity analyses. The figure demonstrates that while the amount of incremental QALYs and costs are uncertain, there is certainty (99.9%) that on average treatment sequences starting with CA yield more QALYs and are less costly and therefore are cost effective compared with treatment sequences starting with AAD. Figures 13 and 14 of the ESM illustrate the cost-effectiveness plane and expected loss curves of all 64 treatment sequences.

### 3.4 Most Cost-Effective Rhythm Control Treatment Sequence
The fully incremental analysis of the probabilistic sensitivity analyses results (Table 4) identified the treatment sequence starting with CA, treating recurring AF with two consecutive AADs before repeat ablations are conducted as most cost effective (CA-AAD-AAD-CA-CA-CA). Figures 11 and 12 of the ESM show the health state trace and line membership trace of this sequence.

Costs are discounted with 3% and QALYs are discounted with 1.5% annually. NB. In a fully incremental analysis, sequences are ranked by cost, then those with higher QALYs are compared sequentially. Sequences with ICERs exceeding the previous option are removed, and ICERs are recalculated. The most cost-effective sequence is the one below the threshold (€20,000/QALY) yielding the highest QALYs, in this case CA-AAD-AAD-CA-CA-CA, despite CA-AAD-AAD-AAD-CA-CA having a lower ICER against a different comparator.

Figure 4 shows that, based on the probabilistic sensitivity analyses, there indeed is certainty (97.5%) that all other sequences are not cost effective relative to CA-AAD-AAD-CA-CA-CA. The costs and effects per line of treatment line (based on deterministic analyses, ESM) showed that the same treatment results in less QALYs and higher costs when used in later lines. This is caused by the aging of patients, which increases their mortality risk resulting in less time to enjoy the benefits of the treatment (in terms of QALYs) while they have higher healthcare costs because of other diseases than AF.

### 3.5 Most Cost-Effective Rhythm Control Sequence with First-Line AAD
While CA is a cost-effective first-line option, patients and doctors may opt for AADs as a first line following shared decision making, during treatment of possible underlying causes of AF, or because of a lack of capacity for first-line CA. Therefore, we also conducted a fully incremental analysis of the 32 sequences starting with AADs. This analysis showed that the most cost-effective sequence after first-line AAD is AAD-AAD-AAD-CA-CA-CA, suggesting that managing the recurrence of AF symptoms after first-line AAD should first be conducted with AADs, before performing CAs (Table 5).

Costs are discounted with 3% and QALYs are discounted with 1.5% annually. NB. In a fully incremental analysis, sequences are ranked by cost, then those with higher QALYs are compared sequentially. Sequences with ICERs exceeding the previous option are removed, and ICERs are recalculated. The most cost-effective sequence is the one below the threshold (€20,000/QALY) yielding the highest QALYs, in this case AAD-AAD-AAD-CA-CA-CA.

Figure 5 shows that, based on the probabilistic sensitivity analyses, there indeed is considerable certainty (91.4%) that all other 31 sequences starting with AAD are not cost effective relative to AAD-AAD-AAD-CA-CA-CA. The results of the one-way sensitivity analysis (Fig. 15 and Table 30 of the ESM) and expected value of perfect information can be found in the ESM. Of note, the probabilities of complications after CA did not impact the cost-effectiveness outcomes in the one-way sensitivity analysis.

### 3.6 Scenario Analysis
In scenario 1, in which we only counted two cardioversions within 1 year as a proxy for recurrence of AF symptoms in the health insurance claims data (instead of every cardioversion), the QALYs were generally slightly higher and the costs were slightly lower, but the ranking of the sequences on incremental net health benefit was comparable and resulted in the same overall conclusions as in the base-case analysis (Table 25 of the ESM). In scenario 2, we found that the assumption that patients were naïve to AADs in line 1 in our model did not have a significant impact on the results as the scenario analyses in which we applied the exposed to AAD input parameters in line 1 did not alter the main findings (Table 26 of the ESM). In scenarios 3 and 4, we found that applying the paroxysmal or persistent AF-specific input parameters did not alter the main findings (Tables 27–28 of the ESM). In scenario 5 where we varied the utility input from 0.01 to 0.2, CA in line 1 generates more QALYs at lower costs than AAD in line 1 in all comparisons.

The results using the AF recurrence based on the multi-state model did not alter the main cost-effectiveness findings of the model. In line with the base-case results, all sequences with first-line CA where more cost effective than those with first-line AAD and the most cost-effective sequences were those that commenced with CA, treated recurrence with AADs and then with re-ablations. The estimated mean time to AF symptom recurrence after first-line CA was about 2 years higher than in the base case and the proportion remaining free of recurrence was about 15 percent points higher over lifetime. The 1-year re-ablation rate in the multi-state model (13.8%) had a larger difference with the re-ablation rate reported by the Dutch Heart Registration (10.4%) than the rate estimated without competing risks (11.1%).

### 3.7 Validation
Validation of the model according to the AdViSHE checklist is reported separately in the ESM. External validation with data from the Dutch Heart registration showed that in our analysis, the proportion of patients with a re-ablation within 1 year after CA was 11.1% compared with 13.8% in the Dutch Heart Registration. The Dutch Heart Registration also counts planned procedures that have not been executed within the first follow-up year. Considering the average waiting time for a CA in the Netherlands, this could impact the re-ablation rate in 1 year, which may (partly) explain the difference in re-ablation rates between the sources.

## 4 Discussion
This study reported on a novel, open source cost-effectiveness model, developed to estimate the lifetime cost effectiveness of sequential rhythm control strategies for AF, populated with data from the Netherlands. The model suggests that first-line CA is cost effective compared with starting with AADs. This finding lends economic support to the European guidelines in which CA is recommended as a first-line option within a shared decision-making rhythm control strategy in patients with paroxysmal AF and can be considered in selected patients with persistent AF to reduce symptoms, recurrence, and progression of AF [5]. There is considerable certainty that the most cost-effective treatment algorithm commences with CA, followed by a maximum of three repeat ablations when AADs have failed to maintain freedom of AF symptoms.

Despite being cost effective, first-line CA in patients with AF eligible for rhythm control is currently not the most frequently applied treatment in the Netherlands. Our health insurance claims data analysis showed that 85% of patients received an AAD prior to undergoing CA. This occurs partly owing to the treatment of underlying causes and the ±6-month waiting time for CA, during which the provision of an AAD may (temporarily) relieve symptoms. When first-line CA is not feasible, the model demonstrated a counterintuitive finding: delaying CA until later lines is more cost effective than using it as second line after AAD. This can be explained by the reduced effectiveness of CA if not provided to naïve patients [18]. In addition, if CA is administered earlier in the treatment sequence, a larger proportion of the cohort receives CA. Consequently, this combination of increased utilization but reduced effectiveness of CA leads to diminished cost effectiveness if CA is provided earlier in the treatment sequence (but not as first line).

The focal point of the analysis was to provide insight into the cost effectiveness of rhythm control treatment sequences, rather than be prescriptive in the type of energy source for CA or types of AAD: both were evaluated as a class. Evaluation of AAD as a class is supported by the design of many RCTs where the AAD comparator arm often consists of a mix of physicians’ choice AADs [4]. Regarding the equivalence of energy source on relative efficacy of CA versus AAD, a network meta-analysis conducted by the National Institute for Health and Care Excellence showed no evidence of significant differences in preventing the recurrence of AF between the energy sources of CA (cryoballoon vs radiofrequency) [15]. While these assumptions are justifiable, they were also required because the data on which the time to recurrence of AF symptoms was estimated reflected the entire population who underwent any type of ablation technique in the Netherlands.

Despite not including real-world evidence or treatment sequencing, previous cost-effectiveness models also demonstrated the cost effectiveness of CA relative to AADs, despite considerable differences in the model structure and total QALYs gained [6–10, 12]. Thus, there seems to be robust health economic evidence for CA as a first-line rhythm control strategy for patients with AF. Interestingly, the cost effectiveness of first-line use of CA is confirmed in our study despite not including stroke risk reductions. Managing stroke risk is of great importance in AF management and several cost-effectiveness models attribute a risk reduction of stroke to CA [6–12], which is in favor of CA. However, in our model, the risk of stroke was not included for the following reasons. First, there is no evidence that CA for AF reduces the risk of stroke relative to AAD in appropriately treated patients with anticoagulated AF [4, 31]. Second, Freedman et al. showed that the residual stroke risk in patients with AF is similar to that of non-AF patients and likely reflects the risk of non-embolic strokes where CA cannot be expected to show benefit [32]. Thus, any stroke risk would be equal between AAD and CA and is accounted for by general population mortality risk (adjusted for AF) and general population morbidity.

The main health benefit of treatment was improved health-related quality of life through reduced AF symptoms. While AF symptoms are generally measured with patient-reported outcomes such as “Atrial Fibrillation Effect on Quality of Life” (AFEQT) [33], the calculation of QALYs requires the measurement of the ‘utility’ derived from health (or disutility due to symptoms avoided), as measured with EQ-5D-5L, which was shown to have a correlation of 0.49 with the AFEQT total score (ESM). There were limited data in the literature on the disutility of AF symptoms. Most studies estimated the difference in utility of patients who underwent CA versus AAD, and while interesting, this confounds treatment efficacy with the estimate of utility, as the difference in utility is a function of both the impact of AF symptoms on utility as well as the ability of the treatment to relieve these symptoms. For the model, we wanted to isolate the impact of AF symptoms on utility, for which we utilized patient-level trial data. The disutility, or loss in health-related quality of life, due to symptoms of 0.068 we used was comparable to the value used in other cost-effectiveness studies of CA despite different methods in its estimation [6, 7, 9–12, 34, 35].

### 4.1 Strengths
This study brings several novelties to the estimation of cost effectiveness of rhythm control strategies for AF. First, it is the first model to combine long-term health insurers claims data, containing over 24,000 patients who underwent CA between 2017 and 2023 with RCT data to best estimate the true benefit of treatments and capture the reduced time to recurrence following repeat ablations. In the meta-analysis, RCT data were also divided by exposure status yielding different relative risks for those pretreated with either AAD or CA. Second, the health insurers claims data allowed the analysis of healthcare consumption differences between those with and without symptoms, demonstrating considerable resource use among those with AF symptoms. Third, the explicit modeling of different treatments sequences has not been conducted before. As a consequence of the model design, the optimal position of first and repeat CA could be estimated. Fourth, health economic models are, more often than not, a black box to policy makers and clinicians. This model, which was developed together with cardiologists, was made open access to facilitate public scrutiny as well as re-use of the model. The use of a GitHub repository should enable users to track any future changes to the model. Note that, despite its public code, some underlying data, such as the health insurance claims data, could not be made public.

### 4.2 Limitations
While the use of health insurance claims data is a strength of this study, its use also results in limitations to the study because the characteristics of the data get carried over to the model. As a consequence, the model adequately simulates the current clinical practice in the Netherlands, but the applicability of the results is restricted to the patients who are currently treated with CA. Therefore, if the current treatment paradigm (e.g., regarding previous treatment with AAD before CA or the type of AF of patients undergoing CA) changes, this would also require an update of our model. The use of this data results in the four first limitations. First, it was not possible to distinguish different types of AF in the healthcare insurers claims database because it did not include patient or disease characteristics, therefore inputs derived from this data source (i.e., time to AF recurrence and healthcare costs) were based on a mix of patients with paroxysmal and persistent AF. As both the health insurance claims data and the Netherlands Heart Registration include practically all patients who underwent CA in the Netherlands, we assumed that the patient characteristics of the Netherlands Heart Registration also apply to the health insurances claims database [14]. This means that we could assume that 71.4% of patients had paroxysmal AF. In addition, the RR and probability of AF recurrence after the first year for first-line treatment and CA exposed patients were determined in a population of patients with paroxysmal AF, but were also applied to the proportion of patients with persistent AF owing to a lack of data for this subgroup. Second, the healthcare insurers claims data showed that 85% of patients used AADs (flecainide, sotalol, propafenone, or amiodarone) before their first CA, but it is unknown whether these are patients who used an AAD while on the waiting list for CA or those who had an AAD as first-line rhythm control treatment and had AF symptom recurrence on the AAD. Therefore, it is unknown whether the data of recurrence of AF after the first CA used in the model reflects a treatment-naive (waiting list) population, and potentially, the time to recurrence is even longer for CA when provided to a truly naïve population. However, to these data we apply a relative risk for CA versus AAD that is derived from RCTs in truly naive populations, mitigating its impact. Third, the lack of patient and disease characteristics in the health insurance claims data precluded subgroup analyses, limiting our ability to identify which patient subgroups would benefit most from CA or AAD. Fourth, we assumed that every cardioversion was a proxy for recurrence of AF symptoms that would initiate a treatment switch (either (re-)ablation or switch of AAD). Although the clinical experts considered the resulting Kaplan–Meier curves to be clinically plausible, the true recurrence of AF symptoms may be lower if cardioversions would not always signify AF symptom recurrence. Possibly, the true recurrence of AF symptoms after CA is lower than included in our model which, if true, would improve the cost-effectiveness profile of CA versus AAD.

Fifth, the time to event model used in the base-case analysis had higher recurrence rates after CA than the multi-state model as it did not account for the competing risk of death. Implementing the complete multi-state model would result in reduced death rates when offering more than two CAs for which there is no evidence. More likely, the finding of reduced death rates at later CAs is the result of survivor bias (patients who live long enough to reach a third or higher CA are healthier), selection bias (patients who are eligible for a third or higher CA are healthier), or both. The base case with the parametric extrapolation of the Kaplan–Meier estimates is thus a conservative estimate of the cost effectiveness of rhythm control strategies, but utilizing recurrence rates from the multi-state model in a scenario analysis did not alter the main findings. We preferred the transition probabilities of the base case over the multi-state model because of the possible survivor and selection bias and the poorer prediction of the 1-year re-ablation rate. Sixth, there were no costs of informal care during the recovery of a CA while there were productivity costs, as there was no data on the amount of informal care patients need after CA.

Finally, in clinical practice, some patients abandon rhythm control strategies before completing the full rhythm control treatment sequence. As shown in Table 2, the proportion of patients transitioning to a “pace and ablate” strategy (His-bundle ablation) increases with each failed CA (1.0% after the first CA to 8.3% after the third or higher CA), reflecting clinical decisions to shift toward rate control when rhythm control proves challenging. This “pace and ablate” strategy was not explicitly modeled in our simulations because doing so would create a counter-intuitive outcome: less effective first-line treatments could appear superior to more effective treatments simply because they lead sooner to the ‘pace and ablate’ strategy. This would distort the comparison between the CA and AAD and would not reflect their true clinical value.

While the findings of the model are specific to the Dutch context, several findings are generalizable to other countries. The meta-analysis of RCTs is the most generalizable input value. The patterns of long-term recurrence rates between first, second, and third or higher CA are also generalizable: the absolute recurrence rates might be country specific, but their declining efficacy over time likely is not. The estimate for quality of life (utility) loss due to symptoms of AF is country specific owing to the use of country-specific utility algorithms. However, differences between countries of this estimate would be small, as it is a disutility rather than an absolute utility. We consider the cost parameters not generalizable to other countries.

## 5 Conclusions
For the Dutch healthcare setting, our model suggests that rhythm control treatment sequences including AF CA are cost effective in comparison to rhythm control treatment sequences only including AADs. Within a shared decision-making process, treatment sequences starting with CA, followed by AADs to manage AF recurrences, with a maximum of three repeat ablations, represent the most cost-effective rhythm control strategy for Dutch patients with symptomatic AF.

# Tables

### Table 1: Relative risks of AF recurrence with AADs versus CAs derived from the meta-analysis of Cochrane Netherlands [4]

| | Paroxysmal AF | Persistent AF | Used in the model |
| :--- | :--- | :--- | :--- |
| No previous AAD or CA | 1.76 (1.34–2.32) | | 1.76 (1.34–2.32) |
| Exposed to AAD | 2.32 (1.78–3.01) | 1.62 (CI 1.40–1.87) | 2.09 (1.71–2.51)<sup>a</sup> |
| Exposed to CA | 2.12 (1.61–2.80) | | 2.12 (1.61–2.80) |

Relative risk (95% CI)
*AADs* anti-arrhythmic drugs, *AF* atrial fibrillation, *CA* catheter ablation, *CI* confidence interval
<sup>a</sup> Weighted average paroxysmal and persistent AF based on distribution in a registry including all patients who underwent CA in 2013–20 in the Netherlands (n = 30,238) using a log transformation [14]

### Table 2: Distribution of events indicating recurrence of atrial fibrillation symptoms

| Events after catheter ablation, n | 1 | 2 | 3+ |
| :--- | :--- | :--- | :--- |
| Recurrence of AF symptoms, no. of patients | 7169 | 1525 | 205 |
| **Type of event, n (%)** | | | |
| Re-ablation | 2403 (33.5%) | 242 (15.9%) | 26 (12.7%) |
| His-bundle ablation | 70 (0.98%) | 47 (3.1%) | 17 (8.3%) |
| MAZE ablation | 67 (0.93%) | 88 (5.8%) | 8 (3.9%) |
| Cardioversion | 4421 (61.7%) | 1086 (71.2%) | 145 (70.7%) |
| New amiodarone prescription | 208 (2.9%) | 62 (4.1%) | 8 (4.4%) |

### Table 3: Patient characteristics of the simulated patient population

| Patient characteristics | Simulated patient population |
| :--- | :--- |
| Age at start of the first treatment, years (mean ± SD) | 61.46 ± 9.82 |
| Sex (%) | 32.52% |
| **Type of AF (%)** | |
| Paroxysmal | 71.40% |
| Persistent | 28.60% |
| **Previous rhythm control treatment (%)** | |
| AAD | 0% |
| CA | 0% |

*AF* atrial fibrillation, *CA* catheter ablation, *SD* standard deviation

### Table 4: Fully incremental analysis of probabilistic sensitivity results of the base-case analysis for all rhythm control treatment sequences (58 strategies that were dominated or extendedly dominated not included)

| Treatment sequence | Societal costs | QALY | Incremental costs | Incremental QALYs | ICER |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CA-AAD-AAD-AAD-AAD-AAD | 196,356 | 12.31 | NA | NA | NA |
| CA-AAD-AAD-AAD-CA-CA | 197,164 | 12.51 | 808 | 0.203 | 3,980 |
| CA-AAD-AAD-CA-CA-CA | 197,562 | 12.54 | 397 | 0.029 | 13,721 |
| CA-AAD-CA-CA-CA-CA | 198,106 | 12.55 | 544 | 0.015 | 37,439 |
| CA-CA-CA-CA-CA-CA | 198,556 | 12.56 | 450 | 0.011 | 41,459 |

*AAD* anti-arrhythmic drug, *CA* catheter ablation, *ICER* incremental cost-effectiveness ratio, *LY* life-year, *NA* not applicable, *QALY* quality-adjusted life-year

### Table 5: Fully incremental analysis of probabilistic sensitivity results of the base-case analysis for rhythm control sequences starting with AADs (28 strategies that were dominated or extendedly dominated not included)

| Treatment sequence | Societal costs | QALY | Incremental costs | Incremental QALYs | ICER |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AAD-AAD-AAD-AAD-AAD-CA | 201,908 | 12.29 | NA | NA | NA |
| AAD-AAD-AAD-CA-CA-CA | 204,051 | 12.50 | 2,143 | 0.204 | 10,515 |
| AAD-CA-AAD-CA-CA-CA | 205,064 | 12.53 | 1,013 | 0.039 | 26,063 |
| AAD-CA-CA-CA-CA-CA | 205,621 | 12.55 | 558 | 0.014 | 39,086 |

*AAD* anti-arrhythmic drug, *CA* catheter ablation, *ICER* incremental cost-effectiveness ratio, *NA* not applicable, *QALY* quality-adjusted life-year, *LY* life-year

# Equations

### Equation 1
$$NHB = \Delta QALYs - (\Delta Costs / Threshold)$$
Where:
- $NHB$: Incremental Net Health Benefit.
- $\Delta QALYs$: Difference in Quality-Adjusted Life Years between the treatment sequence and the reference.
- $\Delta Costs$: Difference in societal costs between the treatment sequence and the reference.
- $Threshold$: Cost-per-QALY threshold (set at €20,000).

# Figures

### Figure 1: Kaplan–Meier curve of time to atrial fibrillation (AF) recurrence by first, second, and third or higher catheter ablation
The figure displays a Kaplan-Meier survival plot showing the proportion of patients without AF recurrence over 8 years.
- **Axes:** Y-axis is "Proportion without AF recurrence" (0% to 100%); X-axis is "Years" (0 to 8).
- **Data Series:**
    - First CA (red): Starts at 100%, drops to ~75% at 2 years, ~60% at 5 years.
    - Second CA (green): Starts at 100%, drops faster, reaching ~50% at 5 years.
    - Third or higher CA (blue): Drops the most rapidly, reaching ~45% at 4 years.
- **Number at risk:**
    - First: 24,286 (0 yr), 11,556 (2 yr), 5,809 (4 yr), 1,576 (6 yr).
    - Second: 4,312 (0 yr), 1,651 (2 yr), 671 (4 yr), 64 (6 yr).
    - Third or higher: 564 (0 yr), 157 (2 yr), 41 (4 yr), 0 (6 yr).

### Figure 2: Conceptual model
A state-transition diagram showing:
- **States:** "Symptomatic AF", "No AF or symptom-free AF", "Dead".
- **Transitions:**
    - From Symptomatic AF to Symptom-free AF via "treatment".
    - From Symptom-free AF to Symptomatic AF via "AF recurrence".
    - From both AF states to "Dead".
- **Side nodes:** "Severe adverse events or discontinuation due to adverse events" linked to the treatment transition.

### Figure 3: Cost-effectiveness plane of grouped comparisons of 32 first-line catheter ablation (CA) sequences with 32 first-line anti-arrhythmic drug (AAD) sequences.
A scatter plot showing the distribution of incremental costs and QALYs.
- **Axes:** Y-axis is "Incremental costs" (€-20,000 to €5,000); X-axis is "Incremental QALYs" (0.0 to 0.6).
- **Trends:** The point cloud is centered in the south-east quadrant, indicating that sequences starting with CA generally result in more QALYs and lower costs (cost-saving) compared to sequences starting with AAD. 99.9% of iterations favor CA.

### Figure 4: Cost effectiveness of alternative sequences to the most cost-effective sequence.
A scatter plot showing 1000 probabilistic sensitivity analysis runs comparing sequences to the optimal strategy (CA-AAD-AAD-CA-CA-CA).
- **Axes:** Y-axis "Incremental costs" (€0 to €20,000); X-axis "Incremental QALYs" (-1.0 to 0.0).
- **Trends:** Shows that most alternatives are less effective (negative incremental QALYs) and some are more expensive. A diagonal line represents the €20,000/QALY threshold. 97.5% certainty that other sequences are not cost-effective.

### Figure 5: Cost effectiveness of alternative sequences to the most cost-effective sequence starting with anti-arrhythmic drugs (AADs).
Scatter plot of PSA results comparing sequences starting with AAD to the best AAD-first strategy (AAD-AAD-AAD-CA-CA-CA).
- **Axes:** Y-axis "Incremental costs" (€-10,000 to €10,000); X-axis "Incremental QALYs" (-1.2 to 0.0).
- **Trends:** Similar to Fig 4, showing high certainty (91.4%) that the chosen sequence is optimal within the AAD-first group.

# Key Numerical Results
- **Sample size (insurance claims data):** n = 24,286 patients.
- **Cost-per-QALY threshold:** €20,000.
- **Probabilistic Sensitivity Analysis (PSA):** 1000 runs with 5000 patients each.
- **Symptom-free over lifetime (first-line CA):** 51.6%.
- **Symptom-free over lifetime (first-line AAD):** 6.9%.
- **Most cost-effective strategy:** CA-AAD-AAD-CA-CA-CA.
- **AF visits in Netherlands (2021):** 150,000 patients.
- **Total AF expenditures (Netherlands 2021):** €219 million.
- **Catheter Ablation share of expenditures:** €71 million (32%).
- **Percentage of patients receiving CA in 2021:** 3.7% (5,618 patients).
- **Dutch Heart Registration size:** >30,000 patients (2013-2020).
- **Population mean age:** 61.4 years.
- **Population sex:** 32.52% female (Table 3), 33% female (Methods text).
- **Paroxysmal AF prevalence:** 71% (Methods text), 71.40% (Table 3).
- **Ablation methods:** Conventional radiofrequency (50.6%), cryoballoon (36.8%), phased radiofrequency (12.3%).
- **Class I/III AAD usage before CA:** 85%.
- **Mean follow-up after first CA:** 2.6 years (SD 2.0, range 0-7, median 2.1).
- **Blanking period:** 90 days.
- **5-year probability of freedom from recurrence:** 61.0% (1st CA), 51.5% (2nd CA), 45.3% (3rd+ CA).
- **Probability of AAD discontinuation (side effects):** 12.1% (AAD-naïve), 22.5% (AAD-exposed).
- **Complication risks (2023):** 0.42% cardiac tamponade, 0.40% phrenic nerve paralysis, 0.65% vascular complications.
- **Excess mortality hazard ratio (AF):** 2.01.
- **30-day mortality after CA:** 0.05%.
- **Mean additional cost of AF symptoms:** €979 per 6 months.
- **AAD cost (6 months):** €60.
- **Total CA cost (6 mo before to 12 mo after):** €14,836.
- **Utility decrement for AF symptoms:** 0.068 (SE 0.023, p = 0.004).
- **Disutility for post-CA complications:** 0.1 for 1 month.
- **Discount rates:** 1.5% for effects, 3% for costs.
- **Deterministic cohort size:** 50,000 patients.
- **Mean life expectancy (at 61 yrs):** Discounted 14.78 years, undiscounted 17.60 years.
- **Mean time to AF recurrence:** First-line CA (10.6 ± 10.1 years) vs AAD (2.4 ± 2.5 years).
- **Lifetime costs:** CA-first sequences (€198,112) vs AAD-first sequences (€204,748).
- **QALYs:** CA-first (12.51) vs AAD-first (12.44).
- **Certainty CA sequences yield more QALYs/less cost:** 99.9%.
- **Certainty CA-AAD-AAD-CA-CA-CA is most cost-effective:** 97.5%.
- **Certainty AAD-AAD-AAD-CA-CA-CA is best AAD-first sequence:** 91.4%.
- **Re-ablation within 1 year (analysis):** 11.1%.
- **Re-ablation within 1 year (Dutch Heart Registration):** 13.8%.
- **Scenario 5 utility variation range:** 0.01 to 0.2.
- **Scenario 6 multi-state 1-year re-ablation rate:** 13.8%.
- **Waiting list time for CA:** ±6 months.
- **His-bundle ablation transition rate:** 1.0% (after 1st CA) to 8.3% (after 3rd+ CA).