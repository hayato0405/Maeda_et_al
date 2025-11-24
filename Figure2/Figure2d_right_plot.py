import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu

Mice_repeat_first_day    = [3,1,1,1,1,2,2,5]
Mice_zigzag_first_day    = [4,3,3,3,2,5,10,9,1,3,7]
MetaRL_repeat_first_day  = [14,17,16,18,9,13,12,5]
MetaRL_zigzag_first_day  = [7,3,9,9,3,3,1,6,12,11]
HDRL_repeat_first_day    = [1,1,1,1,1,1,1,1,1,1]
HDRL_zigzag_first_day    = [3,4,7,11,15,8,4,9,6,6]

pairs = [
    ("Mice",   Mice_repeat_first_day,    Mice_zigzag_first_day),
    ("HDRL",   HDRL_repeat_first_day,    HDRL_zigzag_first_day),
    ("MetaRL", MetaRL_repeat_first_day,  MetaRL_zigzag_first_day),
]

for label, a_data, b_data in pairs:
    stat, p = mannwhitneyu(a_data, b_data, alternative='two-sided')
    stat, p = mannwhitneyu(a_data, b_data, alternative='less')
    print(f"{label} Repeat vs Alternate Mann–Whitney U p-value: {p}")

data_groups = [
    Mice_repeat_first_day, Mice_zigzag_first_day,
    HDRL_repeat_first_day, HDRL_zigzag_first_day,
    MetaRL_repeat_first_day, MetaRL_zigzag_first_day,
]

order = [
    "Mice Repeat", "Mice Alternate",
    "HDRL Repeat", "HDRL Alternate",
    "MetaRL Repeat", "MetaRL Alternate",
]
box_colors = [(58/255,174/255,73/255), (226/255,8/255,129/255)] * 3

fig, ax = plt.subplots(figsize=(12, 6))
bp = ax.boxplot(
    data_groups,
    positions=list(range(len(data_groups))),
    widths=0.5,
    patch_artist=True,
    showfliers=False
)

for i, color in enumerate(box_colors):
    bp['boxes'][i].set_facecolor("none")
    bp['boxes'][i].set_edgecolor(color)
    bp['boxes'][i].set_linewidth(0.5)
    for whisker in bp['whiskers'][2*i:2*i+2]:
        whisker.set_color(color)
        whisker.set_linewidth(0.5)
    for cap in bp['caps'][2*i:2*i+2]:
        cap.set_color(color)
        cap.set_linewidth(0.5)
    bp['medians'][i].set_color(color)
    bp['medians'][i].set_linewidth(0.5)

rng = np.random.default_rng(0)  
for pos, ys in enumerate(data_groups):
    ys = np.array(ys)
    x_jitter = rng.uniform(-0.1, 0.1, size=len(ys))
    ax.scatter(
        np.full(len(ys), pos) + x_jitter,
        ys,
        color="black", s=20, alpha=0.7, zorder=3
    )

ax.set_xticklabels(order, rotation=45, ha='right')
ax.set_ylim(0, 20.1)
ax.set_ylabel("ΔBIC from RL model")
ax.tick_params(axis='both', which='both', direction='in')
plt.tight_layout()
plt.show()
