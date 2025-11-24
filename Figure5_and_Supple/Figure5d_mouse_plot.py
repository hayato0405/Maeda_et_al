import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import wilcoxon

csv_files = [
    "C:/MetaRLProject/sinkei_kaiseki_last/OFC_correct_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/OFC_choice_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/OFC_outcome_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/PPC_choice_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/PPC_outcome_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/PPC_correct_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/HPC_choice_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/HPC_outcome_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/HPC_correct_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/AC_choice_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/AC_outcome_traj.csv",
    "C:/MetaRLProject/sinkei_kaiseki_last/AC_correct_traj.csv",
]

def make_unique(cols):
    seen = {}
    out = []
    for c in cols:
        if c not in seen:
            seen[c] = 0
            out.append(c)
        else:
            seen[c] += 1
            out.append(f"{c}_{seen[c]}")
    return out

def pad_to7(lst):
    return lst + [np.nan]*(7-len(lst))

def col_stats(df, cols):
    meds, stds = [], []
    for c in cols:
        x = df[c].dropna().astype(float)
        meds.append(x.median() if len(x) > 0 else np.nan)
        stds.append(x.std(ddof=1) if len(x) > 1 else np.nan)
    return meds, stds

def wilcoxon_vs_const(x, const=0.5):
    x = pd.Series(x).dropna().astype(float).values
    if len(x) < 1:
        return np.nan
    diffs = x - const
    nonzero = diffs[diffs != 0]
    if len(nonzero) == 0:
        return 1.0
    try:
        _, p = wilcoxon(diffs, zero_method="wilcox", alternative="two-sided", mode="auto")
        return float(p)
    except Exception:
        return np.nan

color_alt = (226/255, 8/255, 129/255)
color_rep = (58/255, 174/255, 73/255)

for path_str in csv_files:
    path = Path(path_str)
    df = pd.read_csv(path)

    new_cols = []
    alt_count = 0
    rep_count = 0
    for c in df.columns:
        cl = c.strip().lower()
        if cl == "alternate":
            alt_count = 0
            new_cols.append("alternate")
        elif cl == "repeat":
            rep_count = 0
            new_cols.append("repeat")
        else:
            if len(new_cols) == 0:
                prefix = "col"
            else:
                prev = new_cols[-1]
                if prev in ["alternate"] or prev.startswith("alt_"):
                    prefix = "alternate"
                elif prev in ["repeat"] or prev.startswith("rep_"):
                    prefix = "repeat"
                else:
                    prefix = "col"
            if prefix == "alternate":
                alt_count += 1
                new_cols.append(f"alt_{alt_count}")
            elif prefix == "repeat":
                rep_count += 1
                new_cols.append(f"rep_{rep_count}")
            else:
                new_cols.append(c)

    df.columns = make_unique(new_cols)

    alt_cols = [f"alt_{i}" for i in range(1, 8) if f"alt_{i}" in df.columns]
    rep_cols = [f"rep_{i}" for i in range(1, 8) if f"rep_{i}" in df.columns]

    alt_meds, alt_stds = col_stats(df, alt_cols)
    rep_meds, rep_stds = col_stats(df, rep_cols)

    x = np.arange(1, 8)
    alt_meds = pad_to7(alt_meds)
    alt_stds = pad_to7(alt_stds)
    rep_meds = pad_to7(rep_meds)
    rep_stds = pad_to7(rep_stds)

    alt_pvals = [wilcoxon_vs_const(df[c], const=0.5) if i < len(alt_cols) else np.nan
                 for i, c in enumerate(alt_cols + [""]*(7-len(alt_cols)))]
    rep_pvals = [wilcoxon_vs_const(df[c], const=0.5) if i < len(rep_cols) else np.nan
                 for i, c in enumerate(rep_cols + [""]*(7-len(rep_cols)))]

    plt.figure()
    plt.errorbar(x, alt_meds, yerr=alt_stds, marker='o', label='alternate', capsize=3, color=color_alt)
    plt.errorbar(x, rep_meds, yerr=rep_stds, marker='o', label='repeat', capsize=3, color=color_rep)
    plt.xlabel("Index (1-7)")
    plt.ylabel("Value")
    plt.axhline(0.5, linestyle="--", color="black")
    plt.xticks(x)
    plt.tick_params(axis='both', which='both', direction='in')
    plt.legend()
    plt.title(f"{path.stem}: Median + STD (Wilcoxon vs 0.5)")

    for i in range(7):
        if not np.isnan(alt_meds[i]) and alt_pvals[i] < 0.05:
            y_alt = alt_meds[i] + (0 if np.isnan(alt_stds[i]) else alt_stds[i]) + 0.015
            plt.scatter(x[i], y_alt, s=30, color=color_alt, zorder=3)
        if not np.isnan(rep_meds[i]) and rep_pvals[i] < 0.05:
            y_rep = rep_meds[i] + (0 if np.isnan(rep_stds[i]) else rep_stds[i]) + 0.015
            plt.scatter(x[i], y_rep, s=30, color=color_rep, zorder=3)

    plt.tight_layout()
    plt.show()
