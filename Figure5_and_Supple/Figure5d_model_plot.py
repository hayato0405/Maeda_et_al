import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import wilcoxon

file_path = "C:/MetaRLProject/Code_HayatoMaeda/Proposed_model_1219/HDRL_traj_prevoutcome.csv"
df = pd.read_csv(file_path)

rep_data = df.loc[:, df.columns.str.contains("Repeat_outcome")].astype(float)
alt_data = df.loc[:, df.columns.str.contains("Alternate_outcome")].astype(float)

x_values = range(1, 6)

rep_mean = rep_data.mean(axis=0)
rep_std = rep_data.std(axis=0)
alt_mean = alt_data.mean(axis=0)
alt_std = alt_data.std(axis=0)

rep_pvals = []
alt_pvals = []
for i in range(rep_data.shape[1]):
    rep_p = wilcoxon(rep_data.iloc[:, i] - 0.5, alternative='two-sided').pvalue
    alt_p = wilcoxon(alt_data.iloc[:, i] - 0.5, alternative='two-sided').pvalue
    rep_pvals.append(rep_p)
    alt_pvals.append(alt_p)

color_rep = (58/255, 174/255, 73/255)
color_alt = (226/255, 8/255, 129/255)

plt.figure(figsize=(6,4))
plt.errorbar(x_values, rep_mean, yerr=rep_std, marker='o', capsize=3, label='Repeat', color=color_rep)
plt.errorbar(x_values, alt_mean, yerr=alt_std, marker='o', capsize=3, label='Alternate', color=color_alt)
plt.axhline(0.5, linestyle='--', color='black')
plt.legend()
plt.ylim(0.4, 1.01)
plt.tick_params(axis='both', which='both', direction='in')
plt.tight_layout()
plt.show()

pval_table = pd.DataFrame({
    "Position": x_values,
    "Repeat_p": rep_pvals,
    "Alternate_p": alt_pvals
})
print(pval_table)