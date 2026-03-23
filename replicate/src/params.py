"""
params.py — Load all parameters from CSVs for the AF rhythm control microsimulation.
Replicates the parameter setup from the R code (model functions.R, workbenchjob_allsequences_basecase.R).
"""
import numpy as np
import pandas as pd
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "processed")


# ---------------------------------------------------------------------------
# Helper functions (matching R functions.R)
# ---------------------------------------------------------------------------
def logit(p):
    return np.log(p / (1 - p))

def expit(x):
    return np.exp(x) / (1 + np.exp(x))

def convert_prob(prob, time, cl):
    """Convert probability from one time period to cycle length."""
    return 1 - (1 - prob) ** (cl / time)

def adjust_inflation(amount, source_year, target_year=2024):
    """Adjust for inflation using Dutch CPI rates."""
    infl_rates = {
        2017: 0.014,
        2018: 0.016,
        2019: 0.012,
        2020: 0.025,
        2021: 0.118,
        2022: 0.030,
        2023: 0.024,
    }
    factor = 1.0
    for yr in range(source_year, target_year):
        factor *= (1 + infl_rates[yr])
    return amount * factor


# ---------------------------------------------------------------------------
# Model settings
# ---------------------------------------------------------------------------
MIN_AGE = 18
MAX_AGE = 108
CL = 0.5          # cycle length in years
N_T = int((MAX_AGE - MIN_AGE) / CL)  # 180 cycles
WTP = 20000.0
D_RC_ANNUAL = 0.03
D_RE_ANNUAL = 0.015

# Convert annual discount rates to per-cycle
D_RC = (1 + D_RC_ANNUAL) ** CL - 1
D_RE = (1 + D_RE_ANNUAL) ** CL - 1

# Discount weight vectors (length n_t+1, for cycles 0..n_t)
V_DWC = 1.0 / ((1 + D_RC) ** np.arange(N_T + 1))
V_DWE = 1.0 / ((1 + D_RE) ** np.arange(N_T + 1))

# State names
V_N = ["SFAF", "SAF", "D"]
N_STATES = len(V_N)

# Mortality hazard ratio
HR_EM = 2.01

# AAD discontinuation
P_DISC_AAD_NAI = 0.121
P_DISC_AAD_EXP = 0.225

# CA complications
P_CT_CA = 26 / 6150
P_PP_CA = 25 / 6211
P_VC_CA = 40 / 6149

# Disutilities
DU_SAF = 0.0683440709178912   # from avatar_utility_coefficients.csv
DU_CT_MO = 0.1
DU_PP_MO = 0.1
DU_VC_MO = 0.1

# Productivity parameters (hardcoded in R)
PROP_WORK_M = 0.681
PROP_WORK_F = 0.572
V_HOURS_PER_WEEK_M = 35.9
V_HOURS_PER_WEEK_F = 27.9
C_HOURLY_WAGE_2022 = 39.88

# Informal care regression parameters (hardcoded in R)
PARAMS_IC_LOG_INTERCEPT = -1.451
PARAMS_IC_LOG_FEMALE = 0.368
PARAMS_IC_LOG_AGE = 0.054
PARAMS_IC_LOG_AGE2 = 0.000
PARAMS_IC_LOG_T2D = -0.061
PARAMS_IC_HOURS_INTERCEPT = 0.497
PARAMS_IC_HOURS_FEMALE = 0.112
PARAMS_IC_HOURS_AGE = 0.019
PARAMS_IC_HOURS_T2D = -0.034

# Life expectancy for informal care calibration
LE_M_77 = 10.3
LE_F_77 = 11.9
C_IC_HR = 18.8
C_IC_77_AF_2YR = 3296.45

# Patient population parameters
AGE_MEAN = 61.46
AGE_SD = 9.82
N_FEMALE = 9816 + 7
N_TOTAL = 30182 + 15
PROP_FEMALE = N_FEMALE / N_TOTAL
N_PAROX = 19527 + 11
N_PERS = 7300 + 3 + 542 + 0
PROP_PAROX = N_PAROX / (N_PAROX + N_PERS)

# RR for CA-exposed (hardcoded scalar in R)
RR_CA_EXP = 2.12

# Proportions after CA in CA-exposed patients (from Vektis)
PROP_AF_CA_CA_EXP_1 = 0.2579740
PROP_AF_CA_CA_EXP_2 = 0.3292506


# ---------------------------------------------------------------------------
# Load CSV data
# ---------------------------------------------------------------------------
def load_params(n_i=50000):
    """Load all parameters and return a dict."""
    p = {}
    p["n_i"] = n_i
    p["cl"] = CL
    p["n_t"] = N_T
    p["min_age"] = MIN_AGE
    p["max_age"] = MAX_AGE
    p["wtp"] = WTP
    p["v_dwc"] = V_DWC
    p["v_dwe"] = V_DWE
    p["hr_em"] = HR_EM
    p["prop_female"] = PROP_FEMALE
    p["prop_parox"] = PROP_PAROX

    # --- Simpson WCC weights ---
    df_wcc = pd.read_csv(os.path.join(DATA_DIR, "simpson_wcc_weights.csv"))
    p["v_wcc"] = df_wcc["wcc"].values  # length n_t+1

    # --- Survival transition probabilities ---
    df_surv = pd.read_csv(os.path.join(DATA_DIR, "survival_transition_probs.csv"))
    # These are indexed 0..n_t (181 rows); tp values at index 0 are 0
    p["tp_ablation1"] = df_surv["tp_ablation1"].values
    p["tp_ablation2"] = df_surv["tp_ablation2"].values
    p["tp_ablation3"] = df_surv["tp_ablation3"].values

    # --- Meta-analysis parameters ---
    df_meta = pd.read_csv(os.path.join(DATA_DIR, "meta_analysis_params.csv"))
    meta = dict(zip(df_meta["parameter"], df_meta["value"]))

    RR_nai = meta["RR_nai"]
    RR_AAD_exp_parox = meta["RR_AAD_exp_parox"]
    RR_AAD_exp_pers = meta["RR_AAD_exp_pers"]
    prop_AF_CA_nai = meta["prop_AF_CA_nai"]
    prop_AF_CA_AAD_exp_parox = meta["prop_AF_CA_AAD_exp_parox"]
    prop_AF_CA_AAD_exp_pers = meta["prop_AF_CA_AAD_exp_pers"]
    p_disc_AAD_exp = meta["p_disc_AAD_exp"]

    p["RR_nai"] = RR_nai
    p["RR_CA_exp"] = RR_CA_EXP
    p["p_disc_AAD_nai"] = P_DISC_AAD_NAI
    p["p_disc_AAD_exp"] = p_disc_AAD_exp

    # Weighted averages (matching R PrepareProbs)
    prop_AF_CA_AAD_exp = expit(
        logit(prop_AF_CA_AAD_exp_parox) * PROP_PAROX +
        logit(prop_AF_CA_AAD_exp_pers) * (1 - PROP_PAROX)
    )
    RR_AAD_exp = np.exp(
        np.log(RR_AAD_exp_parox) * PROP_PAROX +
        np.log(RR_AAD_exp_pers) * (1 - PROP_PAROX)
    )
    p["RR_AAD_exp"] = RR_AAD_exp

    # Proportions of AF recurrence after AAD
    prop_AF_AAD_nai = min(prop_AF_CA_nai * RR_nai, 1.0)
    prop_AF_AAD_AAD_exp = min(prop_AF_CA_AAD_exp * RR_AAD_exp, 1.0)
    prop_AF_AAD_CA_exp_1 = min(PROP_AF_CA_CA_EXP_1 * RR_CA_EXP, 1.0)
    prop_AF_AAD_CA_exp_2 = min(PROP_AF_CA_CA_EXP_2 * RR_CA_EXP, 1.0)

    # Convert 1-year probabilities to cycle-length success probabilities
    # p_SFAF = 1 - convert_prob(prop_AF, 1, cl) is prob of becoming symptom-free
    p["p_SFAF_CA_nai"] = 1 - convert_prob(min(prop_AF_CA_nai, 1.0), 1, CL)
    p["p_SFAF_CA_AAD_exp"] = 1 - convert_prob(min(prop_AF_CA_AAD_exp, 1.0), 1, CL)
    p["p_SFAF_CA_CA_exp_1"] = 1 - convert_prob(min(PROP_AF_CA_CA_EXP_1, 1.0), 1, CL)
    p["p_SFAF_CA_CA_exp_2"] = 1 - convert_prob(min(PROP_AF_CA_CA_EXP_2, 1.0), 1, CL)
    p["p_SFAF_AAD_nai"] = 1 - convert_prob(prop_AF_AAD_nai, 1, CL)
    p["p_SFAF_AAD_AAD_exp"] = 1 - convert_prob(prop_AF_AAD_AAD_exp, 1, CL)
    p["p_SFAF_AAD_CA_exp_1"] = 1 - convert_prob(prop_AF_AAD_CA_exp_1, 1, CL)
    p["p_SFAF_AAD_CA_exp_2"] = 1 - convert_prob(prop_AF_AAD_CA_exp_2, 1, CL)

    # --- Mortality table ---
    df_mort_raw = pd.read_csv(
        os.path.join(DATA_DIR, "sterfte_NL_2019.csv"), sep=";"
    )
    # Build lookup: (Age, Sex) -> p_mort_cl  (Sex: 1=Female, 0=Male)
    mort_records = []
    for _, row in df_mort_raw.iterrows():
        age = int(row["Age"])
        # Female
        r_f = float(row["Female"])
        r_f_cl = r_f * CL
        p_f_cl = 1 - np.exp(-r_f_cl)
        if age == MAX_AGE:
            p_f_cl = 1.0
        mort_records.append({"Age": age, "Sex": 1, "p_mort_cl": p_f_cl})
        # Male
        r_m = float(row["Male"])
        r_m_cl = r_m * CL
        p_m_cl = 1 - np.exp(-r_m_cl)
        if age == MAX_AGE:
            p_m_cl = 1.0
        mort_records.append({"Age": age, "Sex": 0, "p_mort_cl": p_m_cl})
    df_mort = pd.DataFrame(mort_records)
    # Create lookup arrays indexed by (age, sex) for fast access
    # age range 0..108, sex 0 or 1
    mort_lookup = np.zeros((MAX_AGE + 1, 2))
    for _, row in df_mort.iterrows():
        a = int(row["Age"])
        s = int(row["Sex"])
        if a <= MAX_AGE:
            mort_lookup[a, s] = row["p_mort_cl"]
    p["mort_lookup"] = mort_lookup

    # --- Utility by age and sex ---
    df_util = pd.read_csv(os.path.join(DATA_DIR, "utility_by_age_sex.csv"))
    # Build lookup: (age, sex) -> utility
    util_lookup = np.zeros((MAX_AGE + 1, 2))
    for _, row in df_util.iterrows():
        a = int(row["Age"])
        s = int(row["Sex"])
        if a <= MAX_AGE:
            util_lookup[a, s] = row["utility"]
    p["util_lookup"] = util_lookup

    # --- Cost parameters ---
    df_cost = pd.read_csv(os.path.join(DATA_DIR, "cost_params.csv"))
    cost = dict(zip(df_cost["parameter"], df_cost["value"]))

    c_AAD = adjust_inflation(cost["c_AAD"], 2021)
    c_CA_DBC = adjust_inflation(cost["c_CA_DBC"], 2021)
    c_before_CA = adjust_inflation(cost["c_d_before_CA"], 2021)
    c_after_CA = adjust_inflation(cost["c_d_after_CA1"], 2021) + adjust_inflation(cost["c_d_after_CA2"], 2021)
    c_d_SAF = adjust_inflation(cost["c_d_SAF"], 2021)
    c_CA = c_CA_DBC + c_before_CA + c_after_CA

    p["c_AAD"] = c_AAD
    p["c_CA"] = c_CA
    p["c_d_SAF"] = c_d_SAF

    # --- Disutilities ---
    p["du_SAF"] = DU_SAF
    p["du_CT_mo"] = DU_CT_MO
    p["du_PP_mo"] = DU_PP_MO
    p["du_VC_mo"] = DU_VC_MO

    # --- CA complication probs ---
    p["p_CT_CA"] = P_CT_CA
    p["p_PP_CA"] = P_PP_CA
    p["p_VC_CA"] = P_VC_CA

    # --- Future Medical Costs (PAID) ---
    df_fmc = pd.read_csv(os.path.join(DATA_DIR, "PAID_AF_FMC_Unrelated_Costs_2025-02-26.csv"))
    df_fmc.columns = ["Age", "last_y_m", "last_y_f", "other_y_m", "other_y_f"]
    # Extend to age 120 by repeating age 99 row
    last_row = df_fmc.iloc[-1].copy()
    extra_rows = []
    for a in range(100, 121):
        r = last_row.copy()
        r["Age"] = a
        extra_rows.append(r)
    df_fmc = pd.concat([df_fmc, pd.DataFrame(extra_rows)], ignore_index=True)

    # Build lookup arrays: fmc_last[age, sex], fmc_other[age, sex]
    # Sex: 0=male, 1=female
    # Adjust for cycle length and inflation
    fmc_last = np.zeros((MAX_AGE + 10, 2))
    fmc_other = np.zeros((MAX_AGE + 10, 2))
    for _, row in df_fmc.iterrows():
        a = int(row["Age"])
        if a < fmc_last.shape[0]:
            # Male
            fmc_last[a, 0] = adjust_inflation(float(row["last_y_m"]), 2017)
            fmc_other[a, 0] = adjust_inflation(float(row["other_y_m"]) * CL, 2017)
            # Female
            fmc_last[a, 1] = adjust_inflation(float(row["last_y_f"]), 2017)
            fmc_other[a, 1] = adjust_inflation(float(row["other_y_f"]) * CL, 2017)
    p["fmc_last"] = fmc_last
    p["fmc_other"] = fmc_other

    # --- Productivity costs ---
    prop_work = PROP_WORK_M * (1 - PROP_FEMALE) + PROP_WORK_F * PROP_FEMALE

    # Load productivity regression params
    df_prod = pd.read_csv(os.path.join(DATA_DIR, "productivity_params.csv"))
    prod = dict(zip(df_prod["parameter"], df_prod["value"]))
    beta_att_int = prod["beta_reg_attendance_intercept"]
    beta_att_saf = prod["beta_reg_attendance_SAF"]
    beta_pres_int = prod["beta_reg_presenteeism_intercept"]
    beta_pres_saf = prod["beta_reg_presenteeism_SAF"]

    p_SFAF_workattendance = expit(beta_att_int)
    p_SAF_workattendance = expit(beta_att_int + beta_att_saf)

    prop_work_SAF = prop_work * p_SAF_workattendance
    prop_work_SFAF = prop_work * p_SFAF_workattendance

    p_SFAF_presenteeism = expit(beta_pres_int)
    p_SAF_presenteeism = expit(beta_pres_int + beta_pres_saf)

    v_hours_per_week = V_HOURS_PER_WEEK_F * PROP_FEMALE + V_HOURS_PER_WEEK_M * (1 - PROP_FEMALE)
    v_hours_per_cycle = CL * (365.25 / 7) * v_hours_per_week
    c_hourly_wage = adjust_inflation(C_HOURLY_WAGE_2022, 2022)
    c_prod_cycle = v_hours_per_cycle * c_hourly_wage

    c_prod_SFAF_tot = prop_work_SFAF * p_SFAF_presenteeism * c_prod_cycle
    c_prod_SAF_tot = prop_work_SAF * p_SAF_presenteeism * c_prod_cycle
    c_prod_SAF = c_prod_SFAF_tot - c_prod_SAF_tot  # productivity loss due to SAF

    c_prod_CA_recovery = v_hours_per_week * c_hourly_wage * prop_work_SAF

    p["c_prod_SAF"] = c_prod_SAF
    p["c_prod_CA_recovery"] = c_prod_CA_recovery

    # --- Informal care costs ---
    T2D_ref = LE_M_77 * (1 - PROP_FEMALE) + LE_F_77 * PROP_FEMALE
    p_IC_log_val = (PARAMS_IC_LOG_INTERCEPT + PARAMS_IC_LOG_FEMALE * PROP_FEMALE +
                    PARAMS_IC_LOG_AGE * (77 - 70) + PARAMS_IC_LOG_AGE2 * ((77 - 70)**2) +
                    PARAMS_IC_LOG_T2D * T2D_ref)
    p_IC = expit(p_IC_log_val)
    v_hr_IC_log_val = (PARAMS_IC_HOURS_INTERCEPT + PARAMS_IC_HOURS_FEMALE * PROP_FEMALE +
                       PARAMS_IC_HOURS_AGE * (77 - 70) + PARAMS_IC_HOURS_T2D * T2D_ref)
    v_hr_day_IC = np.exp(v_hr_IC_log_val)
    c_IC_77_cl = p_IC * (v_hr_day_IC * 365.25 * CL) * C_IC_HR
    c_IC_77_AF_cl = (C_IC_77_AF_2YR / 2) * CL
    c_IC_SAF = c_IC_77_AF_cl - c_IC_77_cl

    p["c_IC_SAF"] = c_IC_SAF
    p["c_IC_hr"] = C_IC_HR

    # Informal care regression params (for per-patient calculation)
    p["ic_log_intercept"] = PARAMS_IC_LOG_INTERCEPT
    p["ic_log_female"] = PARAMS_IC_LOG_FEMALE
    p["ic_log_age"] = PARAMS_IC_LOG_AGE
    p["ic_log_age2"] = PARAMS_IC_LOG_AGE2
    p["ic_log_t2d"] = PARAMS_IC_LOG_T2D
    p["ic_hours_intercept"] = PARAMS_IC_HOURS_INTERCEPT
    p["ic_hours_female"] = PARAMS_IC_HOURS_FEMALE
    p["ic_hours_age"] = PARAMS_IC_HOURS_AGE
    p["ic_hours_t2d"] = PARAMS_IC_HOURS_T2D

    return p


def generate_patients(n_i, seed=2):
    """Generate patient population. Returns (ages, sexes) arrays."""
    rng = np.random.default_rng(seed)
    # Truncated normal for age
    ages = np.zeros(n_i, dtype=np.int32)
    # Use rejection sampling for truncated normal (matching R's rtruncnorm)
    # We need to match R's exact draws, so we use scipy if available,
    # otherwise manual rejection sampling with numpy
    from scipy.stats import truncnorm
    a_low = (MIN_AGE - AGE_MEAN) / AGE_SD
    a_high = (MAX_AGE - AGE_MEAN) / AGE_SD

    # To match R's set.seed(2), we use R-compatible random generation
    # Since exact seed matching across R/Python is impractical, we use
    # scipy with the same distribution parameters
    raw_ages = truncnorm.rvs(a_low, a_high, loc=AGE_MEAN, scale=AGE_SD,
                              size=n_i, random_state=np.random.RandomState(2))
    # R uses round_age which is floor(x+0.5), equivalent to standard rounding
    ages = np.floor(raw_ages + 0.5).astype(np.int32)
    ages = np.clip(ages, MIN_AGE, MAX_AGE)

    # Sex: Bernoulli(prop_female), 1=female
    sexes = (np.random.RandomState(2).binomial(1, PROP_FEMALE, n_i)).astype(np.int32)
    # Actually in R, both age and sex use the same seed=2 stream sequentially
    # Let's replicate this more carefully using a single RandomState
    rs = np.random.RandomState(2)
    raw_ages = truncnorm.rvs(a_low, a_high, loc=AGE_MEAN, scale=AGE_SD,
                              size=n_i, random_state=rs)
    ages = np.floor(raw_ages + 0.5).astype(np.int32)
    ages = np.clip(ages, MIN_AGE, MAX_AGE)
    sexes = rs.binomial(1, PROP_FEMALE, n_i).astype(np.int32)

    return ages, sexes


def generate_sequences():
    """Generate all 64 treatment sequences (matching R's expand.grid order)."""
    treatments = ["AAD", "CA"]
    sequences = []
    # R's expand.grid varies the first argument fastest
    for l6 in treatments:
        for l5 in treatments:
            for l4 in treatments:
                for l3 in treatments:
                    for l2 in treatments:
                        for l1 in treatments:
                            sequences.append((l1, l2, l3, l4, l5, l6))
    return sequences


if __name__ == "__main__":
    p = load_params(n_i=1000)
    print(f"Parameters loaded. Keys: {len(p)}")
    print(f"  c_AAD = {p['c_AAD']:.2f}")
    print(f"  c_CA = {p['c_CA']:.2f}")
    print(f"  c_d_SAF = {p['c_d_SAF']:.2f}")
    print(f"  c_prod_SAF = {p['c_prod_SAF']:.2f}")
    print(f"  c_prod_CA_recovery = {p['c_prod_CA_recovery']:.2f}")
    print(f"  c_IC_SAF = {p['c_IC_SAF']:.2f}")
    print(f"  p_SFAF_AAD_nai = {p['p_SFAF_AAD_nai']:.6f}")
    print(f"  p_SFAF_CA_nai = {p['p_SFAF_CA_nai']:.6f}")
    print(f"  RR_nai = {p['RR_nai']:.6f}")
    print(f"  RR_AAD_exp = {p['RR_AAD_exp']:.6f}")

    ages, sexes = generate_patients(1000)
    print(f"\n  Patient ages: mean={ages.mean():.2f}, sd={ages.std():.2f}")
    print(f"  Patient sex: {sexes.mean()*100:.1f}% female")

    seqs = generate_sequences()
    print(f"\n  Number of sequences: {len(seqs)}")
    print(f"  First: {'-'.join(seqs[0])}")
    print(f"  Last: {'-'.join(seqs[-1])}")
