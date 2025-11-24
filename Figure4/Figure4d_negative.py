import numpy as np
import matplotlib.pyplot as plt
import os
from scipy.stats import wilcoxon

base_path = "D:/data_forpaper_0731/"
modes = ["repeat", "zigzag"]
iters = ["iter1", "iter2", "iter3", "iter4", "iter5", "iter6", "iter7", "iter8", "iter9", "iter10"]
file_pattern = "advantage_20250219_{}_proposed_softplus_lr0.05_q20_{}.npy"

RPE_all = {mode: [] for mode in modes}

for mode in modes:
    for iter in iters:
        file_path = os.path.join(base_path, file_pattern.format(mode, iter))
        RPE = np.load(file_path)
        
        RPE_reshaped = RPE.reshape(20, 500)
        RPE_neg_bin_mean = []
        
        for bin_data in RPE_reshaped:
            Negative_values = bin_data[bin_data < 0]
            if Negative_values.size > 0:
                mean_Negative = Negative_values.mean()
            else:
                mean_Negative = np.nan
            RPE_neg_bin_mean.append(mean_Negative)
        
        RPE_neg_bin_mean = np.array(RPE_neg_bin_mean)
        RPE_all[mode].append(RPE_neg_bin_mean)

mean_sem_data = {}
for mode in modes:
    data = np.array(RPE_all[mode])  
    mean = np.nanmean(data, axis=0)
    std = np.nanstd(data, axis=0)
    sem = std / np.sqrt(data.shape[0])  
    
    mean_sem_data[mode] = {
        "mean": mean,
        "sem": sem,
        "raw": data
    }

custom_colors = {
    "repeat": (58/255, 174/255, 73/255),
    "zigzag": (226/255, 8/255, 129/255)
}

plt.figure(figsize=(6, 6))

for mode in modes:
    mean = mean_sem_data[mode]["mean"]
    sem = mean_sem_data[mode]["sem"]
    x = np.arange(len(mean))
    
    plt.plot(x, mean, label=f"{mode} mean (Negative only)", color=custom_colors[mode])
    plt.fill_between(x, mean - sem, mean + sem, alpha=0.3, color=custom_colors[mode])

p_values = []
sig_bins = []  

repeat_data = mean_sem_data["repeat"]["raw"]  
zigzag_data = mean_sem_data["zigzag"]["raw"]

for bin_idx in range(repeat_data.shape[1]):
    valid_idx = ~np.isnan(repeat_data[:, bin_idx]) & ~np.isnan(zigzag_data[:, bin_idx])
    if valid_idx.sum() > 0:
        stat, p = wilcoxon(repeat_data[valid_idx, bin_idx], zigzag_data[valid_idx, bin_idx])
        p_values.append(p)
        if p < 0.05:
            sig_bins.append(bin_idx)
    else:
        p_values.append(np.nan)

for bin_idx in sig_bins:
    plt.scatter(bin_idx, -0.29, color="black", marker="*", s=50)

plt.xlabel("Bin index")
plt.ylabel("Mean ± SEM (Negative values)")
plt.legend()
plt.tick_params(axis='both', which='both', direction='in')
plt.title("Mean ± SEM of Negative RPE for Repeat and Zigzag\n(* p < 0.05 Wilcoxon signed-rank test)")
plt.ylim(-0.5, -0.28)
plt.show()

for i, p in enumerate(p_values):
    print(f"Bin {i}: p = {p:.4f}")
