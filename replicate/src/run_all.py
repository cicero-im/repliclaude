"""
run_all.py — Run all 64 treatment sequences, generate results, compare to targets.
"""
import sys
import os
import json
import time
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from params import load_params, generate_sequences
from microsim import run_microsim
from comparison import compare_results, incremental_analysis

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REPLICATE_DIR = os.path.join(PROJECT_ROOT, "replicate")


def run_all(n_i=50000, seed=1, verbose=True):
    """Run all 64 sequences and return results dict."""
    print(f"Loading parameters for n_i={n_i}...")
    params = load_params(n_i=n_i)
    sequences = generate_sequences()

    results = {}
    t0_total = time.time()

    for idx, seq in enumerate(sequences):
        seq_name = "-".join(seq)
        t0 = time.time()
        res = run_microsim(params, seq, n_i=n_i, seed=seed, verbose=False)
        elapsed = time.time() - t0

        results[seq_name] = {
            "tc_hat": float(res["tc_hat"]),
            "te_hat": float(res["te_hat"]),
            "tLY_hat": float(res["tLY_hat"]),
            "tLY_undisc_hat": float(res["tLY_undisc_hat"]),
            "NHB": float(res["NHB"]),
        }

        if verbose:
            print(f"  [{idx+1:2d}/64] {seq_name:30s} "
                  f"Cost={res['tc_hat']:10,.0f}  QALY={res['te_hat']:.4f}  "
                  f"NHB={res['NHB']:.4f}  ({elapsed:.1f}s)")

    total_elapsed = time.time() - t0_total
    if verbose:
        print(f"\nAll 64 sequences done in {total_elapsed:.1f}s")

    return results, params


def save_results(results, filepath):
    """Save results to JSON."""
    with open(filepath, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Results saved to {filepath}")


def format_results_table(results, params):
    """Format results into summary tables matching paper Tables 4 and 5."""
    wtp = params["wtp"]

    # Sort by cost for incremental analysis
    seqs = sorted(results.keys(), key=lambda s: results[s]["tc_hat"])

    # Build DataFrame-like structure
    rows = []
    for s in seqs:
        r = results[s]
        rows.append({
            "sequence": s,
            "cost": r["tc_hat"],
            "qaly": r["te_hat"],
            "NHB": r["NHB"],
            "ly_disc": r["tLY_hat"],
            "ly_undisc": r["tLY_undisc_hat"],
        })

    return rows


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=50000, help="Number of patients")
    parser.add_argument("--seed", type=int, default=1, help="Random seed")
    parser.add_argument("--quick", action="store_true", help="Run only 5 key sequences")
    args = parser.parse_args()

    n_i = args.n

    if args.quick:
        print(f"=== QUICK MODE: Running 5 key sequences with n={n_i} ===")
        params = load_params(n_i=n_i)
        key_seqs = [
            "CA-AAD-AAD-AAD-AAD-AAD",
            "CA-AAD-AAD-CA-CA-CA",
            "CA-CA-CA-CA-CA-CA",
            "AAD-AAD-AAD-CA-CA-CA",
            "AAD-AAD-AAD-AAD-AAD-AAD",
        ]
        results = {}
        for seq_name in key_seqs:
            sequence = tuple(seq_name.split("-"))
            t0 = time.time()
            res = run_microsim(params, sequence, n_i=n_i, seed=args.seed, verbose=False)
            elapsed = time.time() - t0
            results[seq_name] = {
                "tc_hat": float(res["tc_hat"]),
                "te_hat": float(res["te_hat"]),
                "tLY_hat": float(res["tLY_hat"]),
                "tLY_undisc_hat": float(res["tLY_undisc_hat"]),
                "NHB": float(res["NHB"]),
            }
            print(f"  {seq_name:30s} Cost={res['tc_hat']:10,.0f}  QALY={res['te_hat']:.4f}  ({elapsed:.1f}s)")
    else:
        print(f"=== FULL RUN: All 64 sequences with n={n_i} ===")
        results, params = run_all(n_i=n_i, seed=args.seed)

    # Save results
    results_path = os.path.join(REPLICATE_DIR, "results.json")
    save_results(results, results_path)

    # Run comparison
    targets_path = os.path.join(PROJECT_ROOT, "understand", "targets.json")
    comparison = compare_results(results, targets_path)
    comparison_path = os.path.join(REPLICATE_DIR, "comparison.json")
    save_results(comparison, comparison_path)

    # Incremental analysis
    print("\n=== INCREMENTAL ANALYSIS (all sequences) ===")
    ia_all = incremental_analysis(results)
    print(f"\nNon-dominated sequences ({len(ia_all)} total):")
    for row in ia_all:
        icer_str = f"{row['icer']:,.0f}" if row["icer"] is not None else "ref"
        print(f"  {row['sequence']:30s} Cost={row['cost']:10,.0f}  QALY={row['qaly']:.4f}  ICER={icer_str}")

    # CA-first analysis
    ca_first_results = {k: v for k, v in results.items() if k.startswith("CA-")}
    if ca_first_results:
        print("\n=== INCREMENTAL ANALYSIS (CA-first sequences) ===")
        ia_ca = incremental_analysis(ca_first_results)
        for row in ia_ca:
            icer_str = f"{row['icer']:,.0f}" if row["icer"] is not None else "ref"
            print(f"  {row['sequence']:30s} Cost={row['cost']:10,.0f}  QALY={row['qaly']:.4f}  ICER={icer_str}")

    # AAD-first analysis
    aad_first_results = {k: v for k, v in results.items() if k.startswith("AAD-")}
    if aad_first_results:
        print("\n=== INCREMENTAL ANALYSIS (AAD-first sequences) ===")
        ia_aad = incremental_analysis(aad_first_results)
        for row in ia_aad:
            icer_str = f"{row['icer']:,.0f}" if row["icer"] is not None else "ref"
            print(f"  {row['sequence']:30s} Cost={row['cost']:10,.0f}  QALY={row['qaly']:.4f}  ICER={icer_str}")


if __name__ == "__main__":
    main()
