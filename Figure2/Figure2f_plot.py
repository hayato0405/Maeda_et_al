import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import wilcoxon
import pandas as pd

#For details on the model-fitting programs, see our previous paper: https://github.com/funamizu-lab/Wang_et_al_2024

df1 = pd.read_csv("C:/MetaRLProject/Code_HayatoMaeda/Proposed_model_1219/proposed_model_BIC_0312.csv")
df2 = pd.read_csv("C:/MetaRLProject/Code_HayatoMaeda/Standard_deepRL_1217/0311_standardmodel_BIC.csv")
df3 = pd.read_csv("D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/BIC_mouse.csv")

names = ["Proposed_model", "Standard_deepRL", "Mouse"]
dfs   = [df3, df1, df2]
data  = []
labels = []
for name, df in zip(names, dfs):
    rep = (df["Repeat_state"] - df["Repeat_RL"]).dropna()
    alt = (df["Alternate_state"] - df["Alternate_RL"]).dropna()
    data.append(rep.values)
    data.append(alt.values)
    labels.extend([f"{name}_Repeat", f"{name}_Alternate"])

box_colors = [
    (58/255, 174/255, 73/255),  
    (226/255, 8/255, 129/255)  
]
palette = [box_colors[i % 2] for i in range(len(data))]

fig, ax = plt.subplots(figsize=(12, 6))
bp = ax.boxplot(
    data,
    positions=list(range(len(data))),
    widths=0.5,
    patch_artist=True,
    showfliers=False 
)

for i, box in enumerate(bp['boxes']):
    box.set_facecolor('none')
    box.set_edgecolor(palette[i])
    box.set_linewidth(0.5)

for i in range(len(data)):
    col = palette[i]
    bp['whiskers'][2*i].set(color=col, linewidth=0.5)
    bp['whiskers'][2*i+1].set(color=col, linewidth=0.5)
    bp['caps'][2*i].set(color=col, linewidth=0.5)
    bp['caps'][2*i+1].set(color=col, linewidth=0.5)
    bp['medians'][i].set(color=col, linewidth=0.5)

rng = np.random.default_rng(0)  
for pos, vals in enumerate(data):
    clean_vals = vals[~np.isnan(vals)]  
    x_jitter = rng.uniform(-0.1, 0.1, size=len(clean_vals)) 
    ax.scatter(
        np.full(len(clean_vals), pos) + x_jitter,
        clean_vals,
        color="black", s=20, alpha=0.7, zorder=3
    )

ax.axhline(0, color="black", linestyle="--", linewidth=0.5)
ax.tick_params(axis='both', which='both', direction='in')

plt.ylim(-100, 75)
plt.tight_layout()
plt.show()

results = []
for pos, (vals, label) in enumerate(zip(data, labels)):
    vals = np.asarray(vals)
    vals = vals[~np.isnan(vals)]             
    nonzero = vals[vals != 0]                
    if "Repeat" in label:
        alt = "greater"   
        direction = "+"
    else:
        alt = "less"     
        direction = "-"

    if len(nonzero) == 0:
        stat, p = np.nan, np.nan
        n_eff = 0
    else:
        stat, p = wilcoxon(vals, alternative=alt, zero_method="wilcox", correction=False, mode="auto")
        n_eff = len(nonzero)

    results.append({
        "label": label,
        "pos": pos,
        "n_eff": n_eff,  
        "stat": float(stat) if stat == stat else np.nan,
        "p": float(p) if p == p else np.nan,
        "alternative": alt,
        "direction": direction
    })

print(pd.DataFrame(results)[["label", "n_eff", "stat", "p", "alternative"]])