# Extract all parameters from RData files for Python replication
# Run from the AF-rhythmcontrol directory

library(flexsurv)
library(survival)
library(splines)

setwd(here::here())

outdir <- file.path(dirname(here::here()), "processed")
dir.create(outdir, showWarnings = FALSE, recursive = TRUE)

cat("Extracting parameters from RData files...\n")

# ============================================================
# 1. Survival model transition probabilities
# ============================================================
cl <- 0.5
n_t <- (108 - 18) / cl  # 180 cycles

# Helper: convert survival probabilities to transition probabilities
trans_prob <- function(surv) {
  tp <- c(1 - surv[1], -diff(surv) / surv[-length(surv)])
  tp[is.nan(tp) | is.na(tp)] <- 0
  tp[tp < 0] <- 0
  tp[tp > 1] <- 1
  return(tp)
}

# Base case survival models
load(here::here("input", "TTE_AF_Vektis.RData"))

# Extract survival and transition probabilities for ablation 1, 2, 3+
times <- seq(0, n_t * cl, cl)

df_s1 <- summary(best_fit_ablation1, t = times, ci = TRUE)
df_s2 <- summary(best_fit_ablation2, t = times, ci = TRUE)
df_s3 <- summary(best_fit_ablation3, t = times, ci = TRUE)

surv1 <- df_s1[[1]]$est
surv2 <- df_s2[[1]]$est
surv3 <- df_s3[[1]]$est

tp1 <- trans_prob(surv1)
tp2 <- trans_prob(surv2)
tp3 <- trans_prob(surv3)

# Save survival probabilities
df_surv <- data.frame(
  time = times,
  surv_ablation1 = surv1,
  surv_ablation2 = surv2,
  surv_ablation3 = surv3,
  tp_ablation1 = tp1,
  tp_ablation2 = tp2,
  tp_ablation3 = tp3
)
write.csv(df_surv, file.path(outdir, "survival_transition_probs.csv"), row.names = FALSE)
cat("  Saved survival_transition_probs.csv\n")

# Save the model type info
cat("  Best fit ablation 1:", class(best_fit_ablation1)[1], "\n")
cat("  Best fit ablation 2:", class(best_fit_ablation2)[1], "\n")
cat("  Best fit ablation 3:", class(best_fit_ablation3)[1], "\n")

# ============================================================
# 2. Meta-analysis parameters
# ============================================================
load(here::here("input", "meta-analysis-efficacy.RData"))
load(here::here("input", "meta-analyse disc_AAD.RData"))

# Extract all meta-analysis parameters
meta_params <- data.frame(
  parameter = c(
    "RR_nai", "RR_nai_ci_lower", "RR_nai_ci_upper",
    "RR_AAD_exp_parox", "RR_AAD_exp_parox_ci_lower", "RR_AAD_exp_parox_ci_upper",
    "RR_AAD_exp_pers", "RR_AAD_exp_pers_ci_lower", "RR_AAD_exp_pers_ci_upper",
    "prop_AF_CA_nai", "prop_AF_CA_nai_ci_lower", "prop_AF_CA_nai_ci_upper",
    "prop_AF_CA_AAD_exp_parox", "prop_AF_CA_AAD_exp_parox_ci_lower", "prop_AF_CA_AAD_exp_parox_ci_upper",
    "prop_AF_CA_AAD_exp_pers", "prop_AF_CA_AAD_exp_pers_ci_lower", "prop_AF_CA_AAD_exp_pers_ci_upper",
    "p_disc_AAD_exp", "p_disc_AAD_exp_ci_lower", "p_disc_AAD_exp_ci_upper",
    "RR_nai_log_pred", "RR_nai_log_se",
    "RR_AAD_exp_parox_log_pred", "RR_AAD_exp_parox_log_se",
    "RR_AAD_exp_pers_log_pred", "RR_AAD_exp_pers_log_se",
    "prop_AF_CA_nai_logit_pred", "prop_AF_CA_nai_logit_se",
    "prop_AF_CA_AAD_exp_parox_logit_pred", "prop_AF_CA_AAD_exp_parox_logit_se",
    "prop_AF_CA_AAD_exp_pers_logit_pred", "prop_AF_CA_AAD_exp_pers_logit_se"
  ),
  value = c(
    exp(predrema1$pred), exp(predrema1$ci.lb), exp(predrema1$ci.ub),
    exp(predrema2$pred), exp(predrema2$ci.lb), exp(predrema2$ci.ub),
    exp(predrema3$pred), exp(predrema3$ci.lb), exp(predrema3$ci.ub),
    plogis(predrema1i$pred), plogis(predrema1i$ci.lb), plogis(predrema1i$ci.ub),
    plogis(predrema2i$pred), plogis(predrema2i$ci.lb), plogis(predrema2i$ci.ub),
    plogis(predrema3i$pred), plogis(predrema3i$ci.lb), plogis(predrema3i$ci.ub),
    plogis(pred_disc$pred), plogis(pred_disc$ci.lb), plogis(pred_disc$ci.ub),
    predrema1$pred, predrema1$se,
    predrema2$pred, predrema2$se,
    predrema3$pred, predrema3$se,
    predrema1i$pred, predrema1i$se,
    predrema2i$pred, predrema2i$se,
    predrema3i$pred, predrema3i$se
  )
)
write.csv(meta_params, file.path(outdir, "meta_analysis_params.csv"), row.names = FALSE)
cat("  Saved meta_analysis_params.csv\n")

# ============================================================
# 3. Cost parameters from Vektis
# ============================================================
load(here::here("input", "c_Vektis.RData"))

# c_Vektis.RData should contain cost variables
# List all objects that were loaded
cost_vars <- ls()
cat("  Objects in workspace after loading c_Vektis.RData:\n")
for (v in cost_vars) {
  obj <- get(v)
  if (is.numeric(obj) && length(obj) == 1) {
    cat("    ", v, "=", obj, "\n")
  }
}

# Save the cost data
cost_df <- data.frame(
  parameter = c("c_AAD", "c_CA_DBC", "c_d_before_CA", "c_d_after_CA1", "c_d_after_CA2", "c_d_SAF"),
  value = c(
    ifelse(exists("c_AAD"), c_AAD, NA),
    ifelse(exists("c_CA_DBC"), c_CA_DBC, NA),
    ifelse(exists("c_d_before_CA"), c_d_before_CA, NA),
    ifelse(exists("c_d_after_CA1"), c_d_after_CA1, NA),
    ifelse(exists("c_d_after_CA2"), c_d_after_CA2, NA),
    ifelse(exists("c_d_SAF"), c_d_SAF, NA)
  )
)
write.csv(cost_df, file.path(outdir, "cost_params.csv"), row.names = FALSE)
cat("  Saved cost_params.csv\n")

# ============================================================
# 4. Utility model (splines for general population)
# ============================================================
load(here::here("input", "splines_HRQoL.RData"))

# Extract coefficients from the spline model
spline_coef <- mod_splines$coefficients
spline_df <- data.frame(
  coefficient = names(spline_coef),
  value = unname(spline_coef)
)
write.csv(spline_df, file.path(outdir, "utility_spline_coefficients.csv"), row.names = FALSE)
cat("  Saved utility_spline_coefficients.csv\n")

# Generate predicted utilities for age 18-108 for male and female
pred_df <- expand.grid(Age = 18:108, Sex = c(0, 1))
pred_df$utility <- predict(mod_splines, newdata = pred_df)
write.csv(pred_df, file.path(outdir, "utility_by_age_sex.csv"), row.names = FALSE)
cat("  Saved utility_by_age_sex.csv\n")

# ============================================================
# 5. AVATAR-AF utility model
# ============================================================
load(here::here("input", "glm_AVATARAF_NL.RData"))

avatar_params <- data.frame(
  coefficient = names(glm_AVATARAF_NL$coefficients),
  value = unname(glm_AVATARAF_NL$coefficients)
)
write.csv(avatar_params, file.path(outdir, "avatar_utility_coefficients.csv"), row.names = FALSE)
cat("  Saved avatar_utility_coefficients.csv\n")
cat("  du_SAF =", abs(glm_AVATARAF_NL$coefficients[2]), "\n")

# ============================================================
# 6. Productivity regression (beta regression)
# ============================================================
load(here::here("input", "betareg_productivity_AVATARAF_NL.RData"))

prod_params <- data.frame(
  parameter = c(
    "beta_reg_attendance_intercept", "beta_reg_attendance_SAF",
    "beta_reg_presenteeism_intercept", "beta_reg_presenteeism_SAF"
  ),
  value = c(
    beta_reg_attendance$coefficients$mean[1],
    beta_reg_attendance$coefficients$mean[2],
    beta_reg_presenteeism$coefficients$mean[1],
    beta_reg_presenteeism$coefficients$mean[2]
  )
)
write.csv(prod_params, file.path(outdir, "productivity_params.csv"), row.names = FALSE)
cat("  Saved productivity_params.csv\n")

# ============================================================
# 7. Simpson's 1/3 rule weights (from darthtools)
# ============================================================
library(darthtools)
v_wcc <- gen_wcc(n_cycles = n_t, method = "Simpson1/3")
write.csv(data.frame(cycle = 0:n_t, wcc = v_wcc), file.path(outdir, "simpson_wcc_weights.csv"), row.names = FALSE)
cat("  Saved simpson_wcc_weights.csv\n")

# ============================================================
# 8. Scenario TTE (2CV)
# ============================================================
load(here::here("input", "TTE_AF_Vektis_scenario.RData"))
df_s1_sc <- summary(best_fit_ablation1, t = times, ci = TRUE)
df_s2_sc <- summary(best_fit_ablation2, t = times, ci = TRUE)

surv1_sc <- df_s1_sc[[1]]$est
surv2_sc <- df_s2_sc[[1]]$est
tp1_sc <- trans_prob(surv1_sc)
tp2_sc <- trans_prob(surv2_sc)

df_surv_sc <- data.frame(
  time = times,
  surv_ablation1 = surv1_sc,
  surv_ablation2 = surv2_sc,
  tp_ablation1 = tp1_sc,
  tp_ablation2 = tp2_sc
)
write.csv(df_surv_sc, file.path(outdir, "survival_transition_probs_scenario.csv"), row.names = FALSE)
cat("  Saved survival_transition_probs_scenario.csv\n")

cat("\nDone! All parameters extracted to:", outdir, "\n")
