"""
comparison.py — Auto-comparison logic for microsimulation results vs paper targets.
"""
import json
import os


def classify(replicated, target, tolerance_close=0.05, tolerance_match=0.02):
    """
    Classify a replicated value against a target.
    Returns: (status, pct_diff)
        status: "MATCH" (<2%), "CLOSE" (2-5%), "DISCREPANT" (>5%)
    """
    if target is None or target == 0:
        return "N/A", None
    pct_diff = (replicated - target) / abs(target) * 100
    abs_pct = abs(pct_diff)
    if abs_pct <= tolerance_match * 100:
        status = "MATCH"
    elif abs_pct <= tolerance_close * 100:
        status = "CLOSE"
    else:
        status = "DISCREPANT"
    return status, pct_diff


def compare_results(results, targets_path):
    """
    Compare replicated results against paper targets.

    Args:
        results: dict of {sequence_name: {tc_hat, te_hat, ...}}
        targets_path: path to targets.json

    Returns:
        comparison dict with per-cell comparisons
    """
    with open(targets_path, "r") as f:
        targets = json.load(f)

    comparison = {
        "summary": {},
        "table_4": {},
        "table_5": {},
        "key_results": {},
    }

    # --- Table 4: Fully incremental analysis (all sequences) ---
    table4 = targets["tables"]["table_4"]["data"]
    for seq_key, target_vals in table4.items():
        seq_name = seq_key.replace("_", "-")
        if seq_name in results:
            rep = results[seq_name]
            cost_status, cost_diff = classify(rep["tc_hat"], target_vals["societal_costs_eur"])
            qaly_status, qaly_diff = classify(rep["te_hat"], target_vals["qaly"])
            comparison["table_4"][seq_name] = {
                "cost_replicated": round(rep["tc_hat"], 0),
                "cost_target": target_vals["societal_costs_eur"],
                "cost_pct_diff": round(cost_diff, 2) if cost_diff else None,
                "cost_status": cost_status,
                "qaly_replicated": round(rep["te_hat"], 4),
                "qaly_target": target_vals["qaly"],
                "qaly_pct_diff": round(qaly_diff, 2) if qaly_diff else None,
                "qaly_status": qaly_status,
            }
        else:
            comparison["table_4"][seq_name] = {"status": "NOT_RUN"}

    # --- Table 5: AAD-first incremental analysis ---
    table5 = targets["tables"]["table_5"]["data"]
    for seq_key, target_vals in table5.items():
        seq_name = seq_key.replace("_", "-")
        if seq_name in results:
            rep = results[seq_name]
            cost_status, cost_diff = classify(rep["tc_hat"], target_vals["societal_costs_eur"])
            qaly_status, qaly_diff = classify(rep["te_hat"], target_vals["qaly"])
            comparison["table_5"][seq_name] = {
                "cost_replicated": round(rep["tc_hat"], 0),
                "cost_target": target_vals["societal_costs_eur"],
                "cost_pct_diff": round(cost_diff, 2) if cost_diff else None,
                "cost_status": cost_status,
                "qaly_replicated": round(rep["te_hat"], 4),
                "qaly_target": target_vals["qaly"],
                "qaly_pct_diff": round(qaly_diff, 2) if qaly_diff else None,
                "qaly_status": qaly_status,
            }
        else:
            comparison["table_5"][seq_name] = {"status": "NOT_RUN"}

    # --- Key results ---
    kr = targets["key_results"]

    # Life expectancy
    if results:
        # Use any sequence (LY is same across all since mortality doesn't depend on treatment)
        first_seq = list(results.keys())[0]
        rep_ly_disc = results[first_seq].get("tLY_hat", None)
        rep_ly_undisc = results[first_seq].get("tLY_undisc_hat", None)

        if rep_ly_disc:
            ly_disc_status, ly_disc_diff = classify(rep_ly_disc, kr["life_expectancy"]["discounted_remaining_life_years"])
            comparison["key_results"]["discounted_LY"] = {
                "replicated": round(rep_ly_disc, 2),
                "target": kr["life_expectancy"]["discounted_remaining_life_years"],
                "pct_diff": round(ly_disc_diff, 2) if ly_disc_diff else None,
                "status": ly_disc_status,
            }

        if rep_ly_undisc:
            ly_undisc_status, ly_undisc_diff = classify(rep_ly_undisc, kr["life_expectancy"]["undiscounted_remaining_life_years"])
            comparison["key_results"]["undiscounted_LY"] = {
                "replicated": round(rep_ly_undisc, 2),
                "target": kr["life_expectancy"]["undiscounted_remaining_life_years"],
                "pct_diff": round(ly_undisc_diff, 2) if ly_undisc_diff else None,
                "status": ly_undisc_status,
            }

    # CA-first vs AAD-first average costs and QALYs
    ca_first_seqs = {k: v for k, v in results.items() if k.startswith("CA-")}
    aad_first_seqs = {k: v for k, v in results.items() if k.startswith("AAD-")}

    if ca_first_seqs:
        avg_cost_ca = sum(v["tc_hat"] for v in ca_first_seqs.values()) / len(ca_first_seqs)
        avg_qaly_ca = sum(v["te_hat"] for v in ca_first_seqs.values()) / len(ca_first_seqs)
        comparison["key_results"]["ca_first_avg_cost"] = round(avg_cost_ca, 0)
        comparison["key_results"]["ca_first_avg_qaly"] = round(avg_qaly_ca, 4)

    if aad_first_seqs:
        avg_cost_aad = sum(v["tc_hat"] for v in aad_first_seqs.values()) / len(aad_first_seqs)
        avg_qaly_aad = sum(v["te_hat"] for v in aad_first_seqs.values()) / len(aad_first_seqs)
        comparison["key_results"]["aad_first_avg_cost"] = round(avg_cost_aad, 0)
        comparison["key_results"]["aad_first_avg_qaly"] = round(avg_qaly_aad, 4)

    # --- Summary statistics ---
    all_statuses = []
    for table_key in ["table_4", "table_5"]:
        for seq_name, comp in comparison[table_key].items():
            if isinstance(comp, dict) and "cost_status" in comp:
                all_statuses.append(comp["cost_status"])
                all_statuses.append(comp["qaly_status"])

    n_match = sum(1 for s in all_statuses if s == "MATCH")
    n_close = sum(1 for s in all_statuses if s == "CLOSE")
    n_disc = sum(1 for s in all_statuses if s == "DISCREPANT")
    n_na = sum(1 for s in all_statuses if s == "N/A")
    comparison["summary"] = {
        "total_comparisons": len(all_statuses),
        "MATCH": n_match,
        "CLOSE": n_close,
        "DISCREPANT": n_disc,
        "N/A": n_na,
    }

    return comparison


def incremental_analysis(results, wtp=20000):
    """
    Perform fully incremental analysis.

    1. Sort by cost
    2. Remove strongly dominated (higher cost, lower/equal QALY)
    3. Remove extendedly dominated
    4. Calculate ICERs

    Returns list of non-dominated sequences with ICERs.
    """
    # Sort by cost
    sorted_seqs = sorted(results.items(), key=lambda x: x[1]["tc_hat"])

    # Step 1: Remove strongly dominated
    non_dominated = []
    max_qaly = -float("inf")
    for seq_name, res in sorted_seqs:
        cost = res["tc_hat"]
        qaly = res["te_hat"]
        if qaly > max_qaly or not non_dominated:
            non_dominated.append((seq_name, cost, qaly))
            max_qaly = max(max_qaly, qaly)

    # Step 2: Remove extendedly dominated (iterative)
    changed = True
    while changed:
        changed = False
        new_list = [non_dominated[0]]
        for i in range(1, len(non_dominated)):
            if len(new_list) < 1:
                new_list.append(non_dominated[i])
                continue
            # Check if current point is extendedly dominated
            if i < len(non_dominated) - 1:
                prev = new_list[-1]
                curr = non_dominated[i]
                nxt = non_dominated[i + 1]
                # ICER from prev to curr
                dq_pc = curr[2] - prev[2]
                dc_pc = curr[1] - prev[1]
                # ICER from prev to next
                dq_pn = nxt[2] - prev[2]
                dc_pn = nxt[1] - prev[1]
                if dq_pc > 0 and dq_pn > 0:
                    icer_pc = dc_pc / dq_pc
                    icer_pn = dc_pn / dq_pn
                    if icer_pc > icer_pn:
                        # Extendedly dominated
                        changed = True
                        continue
            new_list.append(non_dominated[i])
        non_dominated = new_list

    # Step 3: Calculate ICERs
    output = []
    for i, (seq_name, cost, qaly) in enumerate(non_dominated):
        if i == 0:
            output.append({
                "sequence": seq_name,
                "cost": cost,
                "qaly": qaly,
                "incr_cost": None,
                "incr_qaly": None,
                "icer": None,
            })
        else:
            prev = non_dominated[i - 1]
            incr_cost = cost - prev[1]
            incr_qaly = qaly - prev[2]
            icer = incr_cost / incr_qaly if incr_qaly > 0 else float("inf")
            output.append({
                "sequence": seq_name,
                "cost": cost,
                "qaly": qaly,
                "incr_cost": incr_cost,
                "incr_qaly": incr_qaly,
                "icer": icer,
            })

    return output


if __name__ == "__main__":
    # Quick test with dummy data
    test_results = {
        "CA-AAD-AAD-AAD-AAD-AAD": {"tc_hat": 196000, "te_hat": 12.31, "NHB": 2.5},
        "CA-AAD-AAD-CA-CA-CA": {"tc_hat": 197500, "te_hat": 12.54, "NHB": 2.7},
        "CA-CA-CA-CA-CA-CA": {"tc_hat": 198500, "te_hat": 12.56, "NHB": 2.6},
    }
    ia = incremental_analysis(test_results)
    for row in ia:
        icer_str = f"{row['icer']:,.0f}" if row["icer"] is not None else "ref"
        print(f"  {row['sequence']:30s} ICER={icer_str}")
