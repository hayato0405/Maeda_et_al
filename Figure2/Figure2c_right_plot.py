import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

Mice_data   = [ 
    0.05862734, 0.06208169, 0.15430512 ,0.13011559 , -0.0265241, 0.13293974,
    -0.16631878, -0.05785281, 0.20265875, 0.02711155, 0.11752773 ,-0.0547368,
    -0.08396484 ,0.03068637,  0.01098198, -0.0037603 , 0.15237404 , 0.00312268,
    -0.07710036 , 0.05488316,-0.01330279, 0.0029917 , 0.14728834 ,0.08728185,
    0.0622308 , 0.12167805, -0.00477961, -0.00461066]

HDRL_data   = [
    0.019149145630811947, 0.032276241497362086, -0.00635951050218608,
    0.12175581693299707,   0.013313308230943495,  0.1527259015748409,
    0.05141119909191319,   0.13046218725528383,   0.07623189815671615,
   -0.010840714002289835
]
MetaRL_data = [
   -0.10963437154605846,  0.03353892746969851,   0.019271519691012852,
   -0.043491396875879856, 0.0003622483309921382,  0.006995004233947786,
    0.001388524947147131, -0.10661883624300174,   0.06211260374451697,
    0.016632689717611546
]

df = pd.DataFrame({
    "Model": (["Mice"]   * len(Mice_data) +
              ["H-DRL"] * len(HDRL_data) +
              ["Meta-RL"] * len(MetaRL_data)),
    "Value": Mice_data + HDRL_data + MetaRL_data
})

model_order = ["Mice", "H-DRL", "Meta-RL"]

plt.figure(figsize=(8, 6))
ax = sns.boxplot(
    x="Model", y="Value", data=df,
    order=model_order,  
    width=0.3, fliersize=0,
    boxprops=dict(facecolor="white", edgecolor="black", linewidth=0.8),
    whiskerprops=dict(color="black", linewidth=0.8),
    capprops=dict(color="black", linewidth=0.8),
    medianprops=dict(color="black", linewidth=1.2),
)

rng = np.random.default_rng(0)  
for i, model in enumerate(model_order):
    vals = df[df["Model"] == model]["Value"].values
    x_jitter = rng.uniform(-0.05, 0.05, size=len(vals))  
    ax.scatter(np.full_like(vals, i) + x_jitter, vals,
               color="black", s=20, alpha=0.7, zorder=3)

ax.set_xlabel("")
ax.set_ylabel("Value")
ax.tick_params(axis='both', direction='in')
plt.ylim(-0.25, 0.25)
plt.axhline(y=0, linestyle="--", color="black")
plt.tight_layout()
plt.show()
