import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd

data_new = {
    "rnn.W_in.weight": [0.000328, 0.000264, 0.000195, 0.000193, 0.000294, 0.000273, 0.000232, 0.000240, 0.000282, 0.000331],
    "rnn.W_rec.weight": [0.000131, 0.000267, 0.000348, 0.000342, 0.000184, 0.000343, 0.000314, 0.000116, 0.000157, 0.000986],
    "q_net_hidden.weight": [0.000230, 0.000238, 0.000136, 0.000244, 0.000162, 0.000285, 0.000197, 0.000014, 0.000081, 0.000347],
    "q_net_output.weight": [-0.000319, -0.000290, -0.000258, -0.000128, -0.000277, -0.000072, -0.000158, -0.000367, -0.000201, -0.000193],
}

df_new = pd.DataFrame({
    "Parameter": sum([[k] * len(v) for k, v in data_new.items()], []),
    "Value": sum(data_new.values(), [])
})

order = list(data_new.keys())

plt.figure(figsize=(6, 7.5))
ax = sns.boxplot(
    x="Parameter", y="Value", data=df_new,
    order=order,
    width=0.3, fliersize=0,
    boxprops=dict(facecolor="white", edgecolor="black", linewidth=0.8),
    whiskerprops=dict(color="black", linewidth=0.8),
    capprops=dict(color="black", linewidth=0.8),
    medianprops=dict(color="black", linewidth=1.2),
)

rng = np.random.default_rng(0)
for i, param in enumerate(order):
    vals = df_new[df_new["Parameter"] == param]["Value"].values
    x_jitter = rng.uniform(-0.1, 0.1, size=len(vals)) 
    ax.scatter(np.full_like(vals, i) + x_jitter, vals,
               color="black", s=20, alpha=0.7, zorder=3, marker="o")

ax.tick_params(axis='both', direction='in')
plt.axhline(y=0, linestyle="--", color="black")
plt.xticks(rotation=30)
plt.ylim(-0.0005, 0.0005)
plt.tight_layout()
plt.show()
