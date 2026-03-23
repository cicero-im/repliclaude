"""
microsim.py — The microsimulation engine for the AF rhythm control model.
Faithfully replicates the R MicroSim function from model functions.R.
"""
import numpy as np
from params import load_params, generate_patients, expit, CL, N_T, HR_EM, MAX_AGE


def samplev(probs, rng):
    """
    Vectorised categorical sampling.
    probs: (n_i, n_states) array of transition probabilities per individual.
    Returns: array of state indices (0=SFAF, 1=SAF, 2=D).
    """
    u = rng.random(probs.shape[0])
    cum = np.cumsum(probs, axis=1)
    # For each individual, find first state where cumulative prob >= u
    # Compare u against cumulative thresholds
    states = (u[:, None] >= cum).sum(axis=1)
    states = np.clip(states, 0, probs.shape[1] - 1)
    return states


def run_microsim(params, sequence, n_i, seed=1, verbose=False):
    """
    Run the microsimulation for a single treatment sequence.

    Args:
        params: dict from load_params()
        sequence: tuple of 6 strings, e.g. ("CA", "AAD", "AAD", "CA", "CA", "CA")
        n_i: number of individuals
        seed: random seed
        verbose: print progress

    Returns:
        dict with tc_hat, te_hat, tLY_hat, tLY_undisc_hat, and per-line stats
    """
    cl = params["cl"]
    n_t = params["n_t"]
    TRT = list(sequence)  # TRT[0]=line1, ..., TRT[5]=line6

    # Precompute which lines are CA for exposure tracking
    # TRT indices: 0-based line numbers (line1=0, line2=1, ...)

    # ----- Generate patients -----
    ages_init, sexes = generate_patients(n_i, seed=2)

    # ----- Patient state arrays -----
    age = ages_init.copy().astype(np.float64)        # continuous age for aging
    age_rounded = ages_init.copy().astype(np.int32)   # rounded age for lookups
    age_start = ages_init.copy().astype(np.int32)     # starting age (fixed)
    sex = sexes.copy()

    # Current line: 1-6 for treatment lines, 555=no-treatment, 999=dead
    line = np.ones(n_i, dtype=np.int32)
    # Time on current treatment line (1-indexed, for survival curve lookup)
    time_on_trt = np.ones(n_i, dtype=np.int32)
    # Treatment history flag: 1 if this is first cycle on current CA
    TH = np.zeros(n_i, dtype=np.int32)
    # Exposure trackers
    AAD_exp = np.zeros(n_i, dtype=np.int32)
    CA_exp_1 = np.zeros(n_i, dtype=np.int32)
    CA_exp_2 = np.zeros(n_i, dtype=np.int32)
    # Adverse event flags (reset each cycle)
    disc_AAD = np.zeros(n_i, dtype=np.int32)
    CT_CA = np.zeros(n_i, dtype=np.int32)
    PP_CA = np.zeros(n_i, dtype=np.int32)
    VC_CA = np.zeros(n_i, dtype=np.int32)
    # Death tracker
    death = np.zeros(n_i, dtype=np.int32)

    # Current treatment per patient (0=AAD, 1=CA, 2=no-treatment, 3=dead)
    TRT_AAD = 0
    TRT_CA = 1
    TRT_NOTRT = 2
    TRT_DEAD = 3

    def get_cur_trt(line_arr):
        """Map line numbers to treatment codes."""
        cur = np.zeros(n_i, dtype=np.int32)
        for li in range(6):
            mask = line_arr == (li + 1)
            if TRT[li] == "AAD":
                cur[mask] = TRT_AAD
            else:
                cur[mask] = TRT_CA
        cur[line_arr == 555] = TRT_NOTRT
        cur[line_arr == 999] = TRT_DEAD
        return cur

    # Initialize treatment
    curTrt = get_cur_trt(line)
    # If first line is CA, set TH=1
    TH[:] = (curTrt == TRT_CA).astype(np.int32)

    # ----- Preload parameters -----
    mort_lookup = params["mort_lookup"]
    util_lookup = params["util_lookup"]
    fmc_last = params["fmc_last"]
    fmc_other = params["fmc_other"]

    tp_abl1 = params["tp_ablation1"]
    tp_abl2 = params["tp_ablation2"]
    tp_abl3 = params["tp_ablation3"]

    p_SFAF_CA_nai = params["p_SFAF_CA_nai"]
    p_SFAF_CA_AAD_exp = params["p_SFAF_CA_AAD_exp"]
    p_SFAF_CA_CA_exp_1 = params["p_SFAF_CA_CA_exp_1"]
    p_SFAF_CA_CA_exp_2 = params["p_SFAF_CA_CA_exp_2"]
    p_SFAF_AAD_nai = params["p_SFAF_AAD_nai"]
    p_SFAF_AAD_AAD_exp = params["p_SFAF_AAD_AAD_exp"]
    p_SFAF_AAD_CA_exp_1 = params["p_SFAF_AAD_CA_exp_1"]
    p_SFAF_AAD_CA_exp_2 = params["p_SFAF_AAD_CA_exp_2"]

    RR_nai = params["RR_nai"]
    RR_AAD_exp = params["RR_AAD_exp"]
    RR_CA_exp = params["RR_CA_exp"]

    c_AAD = params["c_AAD"]
    c_CA = params["c_CA"]
    c_d_SAF = params["c_d_SAF"]
    c_prod_SAF = params["c_prod_SAF"]
    c_prod_CA_recovery = params["c_prod_CA_recovery"]
    c_IC_SAF = params["c_IC_SAF"]
    du_SAF = params["du_SAF"]

    p_disc_AAD_nai = params["p_disc_AAD_nai"]
    p_disc_AAD_exp = params["p_disc_AAD_exp"]
    p_CT = params["p_CT_CA"]
    p_PP = params["p_PP_CA"]
    p_VC = params["p_VC_CA"]

    du_CT = params["du_CT_mo"] * cl   # 0.1 * 0.5 = 0.05
    du_PP = params["du_PP_mo"] * cl
    du_VC = params["du_VC_mo"] * cl

    # State encoding: 0=SFAF, 1=SAF, 2=D
    ST_SFAF = 0
    ST_SAF = 1
    ST_D = 2

    # ----- Allocate output matrices -----
    # m_M: health state per cycle (n_i x n_t+1)
    m_M = np.full((n_i, n_t + 1), ST_SAF, dtype=np.int8)  # all start SAF
    m_C = np.zeros((n_i, n_t + 1), dtype=np.float64)
    m_E = np.zeros((n_i, n_t + 1), dtype=np.float64)
    m_L = np.ones((n_i, n_t + 1), dtype=np.int16)
    m_D = np.zeros((n_i, n_t + 1), dtype=np.int8)

    # ----- Helper: lookup mortality prob -----
    def get_p_death(age_arr, sex_arr):
        """Get death probability for each patient."""
        a = np.clip(age_arr, 0, MAX_AGE).astype(np.int32)
        p_mort_cl = mort_lookup[a, sex_arr]
        p_D = 1 - (1 - p_mort_cl) ** HR_EM
        return p_D

    # ----- Helper: lookup utility -----
    def get_utility(age_arr, sex_arr):
        a = np.clip(age_arr, 0, MAX_AGE).astype(np.int32)
        return util_lookup[a, sex_arr]

    # ----- Helper: lookup FMC -----
    def get_fmc_other(age_arr, sex_arr):
        a = np.clip(age_arr, 0, fmc_other.shape[0] - 1).astype(np.int32)
        return fmc_other[a, sex_arr]

    def get_fmc_last(age_arr, sex_arr):
        a = np.clip(age_arr, 0, fmc_last.shape[0] - 1).astype(np.int32)
        return fmc_last[a, sex_arr]

    # ----- Helper: get success probability (SAF->SFAF) -----
    def get_p_SAF_SFAF(curTrt, AAD_exp, CA_exp_1, CA_exp_2):
        """Treatment success probability in first cycle on new line."""
        p = np.zeros(n_i, dtype=np.float64)
        # AAD naive
        m = (curTrt == TRT_AAD) & (AAD_exp == 0) & (CA_exp_1 == 0)
        p[m] = p_SFAF_AAD_nai
        # AAD, AAD-exposed
        m = (curTrt == TRT_AAD) & (AAD_exp == 1) & (CA_exp_1 == 0)
        p[m] = p_SFAF_AAD_AAD_exp
        # AAD, CA-exposed (1 CA)
        m = (curTrt == TRT_AAD) & (CA_exp_1 == 1) & (CA_exp_2 == 0)
        p[m] = p_SFAF_AAD_CA_exp_1
        # AAD, CA-exposed (2+ CA)
        m = (curTrt == TRT_AAD) & (CA_exp_2 == 1)
        p[m] = p_SFAF_AAD_CA_exp_2
        # CA naive
        m = (curTrt == TRT_CA) & (AAD_exp == 0) & (CA_exp_1 == 0)
        p[m] = p_SFAF_CA_nai
        # CA, AAD-exposed
        m = (curTrt == TRT_CA) & (AAD_exp == 1) & (CA_exp_1 == 0)
        p[m] = p_SFAF_CA_AAD_exp
        # CA, CA-exposed (1 CA)
        m = (curTrt == TRT_CA) & (CA_exp_1 == 1) & (CA_exp_2 == 0)
        p[m] = p_SFAF_CA_CA_exp_1
        # CA, CA-exposed (2+ CA)
        m = (curTrt == TRT_CA) & (CA_exp_2 == 1)
        p[m] = p_SFAF_CA_CA_exp_2
        # no-treatment: 0
        p[curTrt == TRT_NOTRT] = 0
        return p

    # ----- Helper: get recurrence probability (SFAF->SAF) -----
    def get_p_SFAF_SAF(curTrt, AAD_exp, CA_exp_1, CA_exp_2, time_arr, p_D):
        """Time-dependent recurrence from SFAF to SAF."""
        p = np.zeros(n_i, dtype=np.float64)
        # Clip time index to valid range (0..n_t)
        t_idx = np.clip(time_arr, 0, len(tp_abl1) - 1)

        # --- AAD on L1 curve (naive or AAD-exposed, no CA) ---
        m = (curTrt == TRT_AAD) & (AAD_exp == 0) & (CA_exp_1 == 0)
        if m.any():
            vals = tp_abl1[t_idx[m]] * RR_nai
            p[m] = np.minimum(vals, 1.0)

        m = (curTrt == TRT_AAD) & (AAD_exp == 1) & (CA_exp_1 == 0)
        if m.any():
            vals = tp_abl1[t_idx[m]] * RR_AAD_exp
            p[m] = np.minimum(vals, 1.0)

        # --- AAD on L2 curve (CA-exposed 1) ---
        m = (curTrt == TRT_AAD) & (CA_exp_1 == 1) & (CA_exp_2 == 0)
        if m.any():
            vals = tp_abl2[t_idx[m]] * RR_CA_exp
            p[m] = np.minimum(vals, 1.0)

        # --- AAD on L3 curve (CA-exposed 2+) ---
        m = (curTrt == TRT_AAD) & (CA_exp_2 == 1)
        if m.any():
            vals = tp_abl3[t_idx[m]] * RR_CA_exp
            p[m] = np.minimum(vals, 1.0)

        # --- CA on L1 curve ---
        m = (curTrt == TRT_CA) & (CA_exp_1 == 0)
        if m.any():
            p[m] = tp_abl1[t_idx[m]]

        # --- CA on L2 curve ---
        m = (curTrt == TRT_CA) & (CA_exp_1 == 1) & (CA_exp_2 == 0)
        if m.any():
            p[m] = tp_abl2[t_idx[m]]

        # --- CA on L3 curve ---
        m = (curTrt == TRT_CA) & (CA_exp_2 == 1)
        if m.any():
            p[m] = tp_abl3[t_idx[m]]

        # --- no-treatment: recurrence = 1 - p_D (all go back to SAF) ---
        m = (curTrt == TRT_NOTRT)
        p[m] = 1 - p_D[m]

        return p

    # ----- Cycle 0: compute costs and effects -----
    # At cycle 0, everyone is in SAF
    M_t = m_M[:, 0].copy()

    def compute_costs(M_t, curTrt, TH_arr, age_arr, sex_arr, death_arr):
        """Compute per-patient costs for the current cycle."""
        c = np.zeros(n_i, dtype=np.float64)
        fmc_oth = get_fmc_other(age_arr, sex_arr)
        fmc_lst = get_fmc_last(age_arr, sex_arr)
        under_68 = (age_arr < 68).astype(np.float64)

        # SFAF + AAD
        m = (M_t == ST_SFAF) & (curTrt == TRT_AAD)
        c[m] = c_AAD + fmc_oth[m]

        # SFAF + CA
        m = (M_t == ST_SFAF) & (curTrt == TRT_CA)
        c[m] = (c_CA * TH_arr[m] + fmc_oth[m] +
                c_prod_CA_recovery * TH_arr[m] * under_68[m])

        # SFAF + no-treatment
        m = (M_t == ST_SFAF) & (curTrt == TRT_NOTRT)
        c[m] = fmc_oth[m]

        # SAF + AAD
        m = (M_t == ST_SAF) & (curTrt == TRT_AAD)
        c[m] = c_AAD + c_d_SAF + fmc_oth[m] + c_prod_SAF * under_68[m]

        # SAF + CA
        m = (M_t == ST_SAF) & (curTrt == TRT_CA)
        c[m] = (c_CA + c_d_SAF + fmc_oth[m] + c_prod_SAF * under_68[m] +
                c_prod_CA_recovery * TH_arr[m] * under_68[m])

        # SAF + no-treatment
        m = (M_t == ST_SAF) & (curTrt == TRT_NOTRT)
        c[m] = c_d_SAF + fmc_oth[m] + c_prod_SAF * under_68[m]

        # Dead
        m = (M_t == ST_D)
        c[m] = fmc_lst[m] * death_arr[m]

        return c

    def compute_effects(M_t, age_arr, sex_arr, CT_arr, PP_arr, VC_arr):
        """Compute per-patient QALYs for the current cycle."""
        u = get_utility(age_arr, sex_arr)
        du_AE = CT_arr * du_CT + PP_arr * du_PP + VC_arr * du_VC

        # SFAF: baseline - complication disutility
        m = (M_t == ST_SFAF)
        u[m] = u[m] - du_AE[m]

        # SAF: baseline - complication disutility - du_SAF
        m = (M_t == ST_SAF)
        u[m] = u[m] - du_AE[m] - du_SAF

        # Dead
        u[M_t == ST_D] = 0

        return u * cl  # QALYs

    m_C[:, 0] = compute_costs(M_t, curTrt, TH, age_rounded, sex, death)
    m_E[:, 0] = compute_effects(M_t, age_rounded, sex, CT_CA, PP_CA, VC_CA)

    # ----- Main simulation loop -----
    for t in range(1, n_t + 1):
        rng = np.random.RandomState(seed + t)

        M_prev = m_M[:, t - 1].copy()
        line_prev = line.copy()

        # --- Transition probabilities ---
        p_D = get_p_death(age_rounded, sex)
        p_SAF_SFAF = get_p_SAF_SFAF(curTrt, AAD_exp, CA_exp_1, CA_exp_2)
        p_SFAF_SAF = get_p_SFAF_SAF(curTrt, AAD_exp, CA_exp_1, CA_exp_2, time_on_trt, p_D)

        # Build transition probability matrix (n_i x 3)
        m_P = np.zeros((n_i, 3), dtype=np.float64)

        # For SFAF patients
        sfaf = (M_prev == ST_SFAF)
        m_P[sfaf, 0] = 1 - p_SFAF_SAF[sfaf] - p_D[sfaf]  # stay SFAF
        m_P[sfaf, 1] = p_SFAF_SAF[sfaf]                     # -> SAF
        m_P[sfaf, 2] = p_D[sfaf]                             # -> D

        # For SAF patients
        saf = (M_prev == ST_SAF)
        m_P[saf, 0] = p_SAF_SFAF[saf]                       # -> SFAF
        m_P[saf, 1] = 1 - p_SAF_SFAF[saf] - p_D[saf]       # stay SAF
        m_P[saf, 2] = p_D[saf]                               # -> D

        # For dead patients
        dead = (M_prev == ST_D)
        m_P[dead, 2] = 1.0

        # Fix any negative probabilities from floating point
        m_P = np.maximum(m_P, 0.0)
        # Renormalize
        row_sums = m_P.sum(axis=1, keepdims=True)
        row_sums[row_sums == 0] = 1.0
        m_P = m_P / row_sums

        # Sample next state
        M_next = samplev(m_P, rng)
        m_M[:, t] = M_next

        # --- AAD discontinuation ---
        disc_AAD[:] = 0
        m_aad_nai = (curTrt == TRT_AAD) & (AAD_exp == 0)
        if m_aad_nai.any():
            disc_AAD[m_aad_nai] = rng.binomial(1, p_disc_AAD_nai, m_aad_nai.sum())
        m_aad_exp = (curTrt == TRT_AAD) & (AAD_exp == 1)
        if m_aad_exp.any():
            disc_AAD[m_aad_exp] = rng.binomial(1, p_disc_AAD_exp, m_aad_exp.sum())

        # --- CA adverse events (first cycle on CA only) ---
        CT_CA[:] = 0
        PP_CA[:] = 0
        VC_CA[:] = 0
        m_ca_th = (curTrt == TRT_CA) & (TH == 1)
        if m_ca_th.any():
            n_ca = m_ca_th.sum()
            PP_CA[m_ca_th] = rng.binomial(1, p_PP, n_ca)
            CT_CA[m_ca_th] = rng.binomial(1, p_CT, n_ca)
            VC_CA[m_ca_th] = rng.binomial(1, p_VC, n_ca)

        # --- Line switching ---
        # SFAF & no disc: stay on same line (already the case)
        # SFAF & disc_AAD=1 & line < 6: advance
        m = (M_next == ST_SFAF) & (disc_AAD == 1) & (line < 6)
        line[m] = line[m] + 1
        # SFAF & disc_AAD=1 & line >= 6: no-treatment
        m = (M_next == ST_SFAF) & (disc_AAD == 1) & (line >= 6)
        line[m] = 555
        # SAF & line < 6: advance
        m = (M_next == ST_SAF) & (line < 6)
        line[m] = line[m] + 1
        # SAF & line >= 6: no-treatment
        m = (M_next == ST_SAF) & (line >= 6)
        line[m] = 555
        # Dead
        line[M_next == ST_D] = 999

        m_L[:, t] = line

        # --- Update current treatment ---
        curTrt = get_cur_trt(line)

        # --- Update TH (first cycle on CA if line changed) ---
        TH[:] = ((curTrt == TRT_CA) & (line_prev != line)).astype(np.int32)

        # --- Update exposure trackers ---
        for li in range(5):  # lines 1-5 (indices 0-4)
            if TRT[li] == "AAD":
                AAD_exp[(line > (li + 1))] = np.maximum(AAD_exp[(line > (li + 1))],
                    1 if TRT[li] == "AAD" else 0)

        # More precise exposure tracking (matching R exactly)
        # Reset and recompute each cycle to match R logic
        # AAD exposure: was on AAD in any previous line
        for li in range(5):
            if TRT[li] == "AAD":
                AAD_exp[line > (li + 1)] = 1

        # CA exposure (at least 1)
        for li in range(5):
            if TRT[li] == "CA":
                CA_exp_1[line > (li + 1)] = 1

        # CA exposure (at least 2)
        ca_lines = [i for i in range(6) if TRT[i] == "CA"]
        for i in range(len(ca_lines)):
            for j in range(i + 1, len(ca_lines)):
                l1_idx = ca_lines[i]
                l2_idx = ca_lines[j]
                # Patient must be past both CA lines
                CA_exp_2[line > (l2_idx + 1)] = 1

        # --- Reset adverse event flags ---
        disc_AAD[:] = 0
        # (CT_CA, PP_CA, VC_CA kept for effect calculation below, then reset)

        # --- Update age ---
        alive = (M_next != ST_D)
        age[alive] += cl
        age_rounded[alive] = np.floor(age[alive] + 0.5).astype(np.int32)
        age_rounded = np.clip(age_rounded, 0, MAX_AGE)

        # --- Death tracking for FMC last year ---
        m_D_prev = m_D[:, t - 1] if t > 0 else np.zeros(n_i, dtype=np.int8)
        m_D[:, t] = (M_next == ST_D).astype(np.int8)
        death[:] = ((m_D_prev == 0) & (m_D[:, t] == 1)).astype(np.int32)

        # --- Compute costs and effects ---
        m_C[:, t] = compute_costs(M_next, curTrt, TH, age_rounded, sex, death)
        m_E[:, t] = compute_effects(M_next, age_rounded, sex, CT_CA, PP_CA, VC_CA)

        # --- Reset AE flags after use ---
        CT_CA[:] = 0
        PP_CA[:] = 0
        VC_CA[:] = 0

        # --- Update time on treatment ---
        time_on_trt = np.where(line_prev != line, 1, time_on_trt + 1)
        time_on_trt = np.clip(time_on_trt, 1, len(tp_abl1) - 1)

        if verbose and t % (n_t // 10) == 0:
            pct = t / n_t * 100
            print(f"  {pct:.0f}% done (cycle {t}/{n_t})")

    # ----- Informal care costs -----
    if verbose:
        print("  Computing informal care costs...")

    # Time to death per individual (in years)
    alive_cycles = np.sum(m_M != ST_D, axis=1)  # number of alive cycles
    T2D_data = alive_cycles * cl  # time to death in years

    # Compute annual informal care costs matrix
    max_years = int((n_t + 1) * cl)
    m_C_IC_a = np.zeros((n_i, max_years), dtype=np.float64)

    # Vectorized computation of informal care costs
    ic_log_int = params["ic_log_intercept"]
    ic_log_fem = params["ic_log_female"]
    ic_log_age = params["ic_log_age"]
    ic_log_age2 = params["ic_log_age2"]
    ic_log_t2d = params["ic_log_t2d"]
    ic_hr_int = params["ic_hours_intercept"]
    ic_hr_fem = params["ic_hours_female"]
    ic_hr_age = params["ic_hours_age"]
    ic_hr_t2d = params["ic_hours_t2d"]
    c_ic_hr = params["c_IC_hr"]

    # For each year t (1..T2D), compute costs for all patients alive at that year
    for yr in range(1, max_years + 1):
        alive_mask = (T2D_data >= yr)
        if not alive_mask.any():
            break
        idx = alive_mask
        age_t = age_start[idx] + yr
        t2d_remain = T2D_data[idx] - yr

        p_care_log = (ic_log_int + ic_log_fem * sex[idx] +
                      ic_log_age * (age_t - 70) +
                      ic_log_age2 * ((age_t - 70)**2) +
                      ic_log_t2d * t2d_remain)
        v_hour_log = (ic_hr_int + ic_hr_fem * sex[idx] +
                      ic_hr_age * (age_t - 70) +
                      ic_hr_t2d * t2d_remain)

        annual_cost = expit(p_care_log) * np.exp(v_hour_log) * c_ic_hr * 365.25
        if yr <= max_years:
            m_C_IC_a[idx, yr - 1] = annual_cost

    # Convert annual to per-cycle (each year splits into 2 cycles)
    m_C_IC_cl = np.zeros((n_i, n_t + 1), dtype=np.float64)
    for h in range(max_years):
        col1 = 2 * h
        col2 = 2 * h + 1
        if col1 < n_t + 1:
            m_C_IC_cl[:, col1] = m_C_IC_a[:, h] * cl
        if col2 < n_t + 1:
            m_C_IC_cl[:, col2] = m_C_IC_a[:, h] * cl

    # Add AF-specific informal care burden for SAF cycles
    m_C_IC_cl[m_M == ST_SAF] += c_IC_SAF

    # Replace NaN with 0
    m_C_IC_cl = np.nan_to_num(m_C_IC_cl, nan=0.0)

    # Add informal care costs to total costs
    m_C = m_C + m_C_IC_cl

    # ----- Discounting and aggregation -----
    v_dwc = params["v_dwc"]
    v_dwe = params["v_dwe"]
    v_wcc = params["v_wcc"]

    # Life years (undiscounted)
    m_LY = np.where(m_M == ST_D, 0, cl)

    # Total discounted values per individual
    tc = m_C @ (v_dwc * v_wcc)          # total discounted cost
    te = m_E @ (v_dwe * v_wcc)          # total discounted QALYs
    tLY = m_LY @ (v_dwe * v_wcc)        # total discounted LYs
    tLY_undisc = m_LY @ v_wcc           # total undiscounted LYs

    tc_hat = np.mean(tc)
    te_hat = np.mean(te)
    tLY_hat = np.mean(tLY)
    tLY_undisc_hat = np.mean(tLY_undisc)

    # ----- Per-line statistics -----
    # Time on each treatment line and proportion receiving each line
    m_ToT = m_L[:, 1:].copy()  # remove cycle 0
    m_ToT[m_M[:, 1:] == ST_D] = -1  # mark dead

    line_stats = {}
    import warnings
    for li in range(1, 7):
        counts = np.sum(m_ToT == li, axis=1).astype(np.float64)
        counts[counts == 0] = np.nan
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            line_stats[f"t_L{li}"] = float(np.nanmean(counts) * cl) if np.any(~np.isnan(counts)) else 0.0
        line_stats[f"p_L{li}"] = (np.sum(~np.isnan(counts)) / n_i) * 100

    # No-treatment
    counts_nt = np.sum(m_ToT == 555, axis=1).astype(np.float64)
    counts_nt[counts_nt == 0] = np.nan
    line_stats["t_noTrt"] = np.nanmean(counts_nt) * cl
    line_stats["p_noTrt"] = (np.sum(~np.isnan(counts_nt)) / n_i) * 100

    results = {
        "tc_hat": tc_hat,
        "te_hat": te_hat,
        "tLY_hat": tLY_hat,
        "tLY_undisc_hat": tLY_undisc_hat,
        "NHB": te_hat - tc_hat / params["wtp"],
        "tc": tc,
        "te": te,
    }
    results.update(line_stats)

    return results


if __name__ == "__main__":
    import time
    print("Loading parameters...")
    params = load_params(n_i=1000)

    seq_name = "CA-AAD-AAD-CA-CA-CA"
    sequence = tuple(seq_name.split("-"))
    print(f"\nRunning microsim for {seq_name} with n=1000...")
    t0 = time.time()
    res = run_microsim(params, sequence, n_i=1000, seed=1, verbose=True)
    elapsed = time.time() - t0
    print(f"\nDone in {elapsed:.1f}s")
    print(f"  tc_hat = {res['tc_hat']:.0f}")
    print(f"  te_hat = {res['te_hat']:.4f}")
    print(f"  tLY_hat = {res['tLY_hat']:.4f}")
    print(f"  tLY_undisc = {res['tLY_undisc_hat']:.4f}")
    print(f"  NHB = {res['NHB']:.4f}")
