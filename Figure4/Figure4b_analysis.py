import os
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.model_selection import KFold
from scipy.stats import norm
from datetime import datetime

now = datetime.now()
print(now)
folder_path = "D:/data_forpaper_0731/"
n_cv        = 10     
n_rep       = 100   
alpha       = 0.05   
threshold_z = norm.ppf(1 - alpha/2) 

var_names = [
    'prev_choice', 'prev_correct', 'prev_outcome',
    'curr_choice', 'curr_correct'
]

all_props  = []
iter_names = []

for it in range(1, 11):
    now = datetime.now()
    print(now)
    hx_file  = os.path.join(folder_path,
        f'hx_20250222_zigzagtest_proposed_softplus_lr0.05_q20_iter{it}.csv')
    res_file = os.path.join(folder_path,
        f'results_20250222_zigzagtest_proposed_softplus_lr0.05_q20_iter{it}.csv')

    if not (os.path.exists(hx_file) and os.path.exists(res_file)):
        print(f"Warning")
        continue

    hx_raw = pd.read_csv(hx_file).values[:1500]
    #hx_raw = pd.read_csv(hx_file).values[1500:3000]
    #hx_raw = pd.read_csv(hx_file).values[3000:4500]
    #hx_raw = pd.read_csv(hx_file).values[4500:6000]
    #hx_raw = pd.read_csv(hx_file).values[6000:7500]
    hx_all = hx_raw[np.arange(1500) % 3 == 2]

    result  = pd.read_csv(res_file).values[:500, :2].astype(int)
    #result  = pd.read_csv(res_file).values[500:1000, :2].astype(int)
    #result  = pd.read_csv(res_file).values[1000:1500, :2].astype(int)
    #result  = pd.read_csv(res_file).values[1500:2000, :2].astype(int)
    #result  = pd.read_csv(res_file).values[2000:2500, :2].astype(int)
    correct = result[:, 0]
    choice  = result[:, 1]
    outcome = np.abs(choice - correct)

    prev_choice  = choice[:-1];   curr_choice  = choice[1:]
    prev_correct = correct[:-1];  curr_correct = correct[1:]
    prev_outcome = outcome[:-1]

    hx_curr = hx_all[1:, :]
    n_samples, n_neurons = hx_curr.shape

    X_full = np.column_stack([
        prev_choice,
        prev_correct,
        prev_outcome,
        curr_choice,
        curr_correct
    ])
    X_full = sm.add_constant(X_full)  

    sig_counts = np.zeros(len(var_names), dtype=int)

    for neuron_idx in range(n_neurons):
        y = hx_curr[:, neuron_idx]

        dev_full = np.zeros(n_rep)
        for rep in range(n_rep):
            kf = KFold(n_splits=n_cv, shuffle=True, random_state=rep)
            fold_devs = []
            for train_idx, test_idx in kf.split(np.arange(n_samples)):
                mod = sm.GLM(y[train_idx], X_full[train_idx],
                             family=sm.families.Gaussian()).fit()
                mu_test = mod.predict(X_full[test_idx])
                fold_devs.append(np.sum((y[test_idx] - mu_test) ** 2))
            dev_full[rep] = np.mean(fold_devs)
        mean_full = np.mean(dev_full)

        for j in range(len(var_names)):
            cols = [0] + [i+1 for i in range(len(var_names)) if i != j]
            X_red = X_full[:, cols]

            dev_red = np.zeros(n_rep)
            for rep in range(n_rep):
                kf = KFold(n_splits=n_cv, shuffle=True, random_state=rep)
                fold_devs = []
                for train_idx, test_idx in kf.split(np.arange(n_samples)):
                    mod = sm.GLM(y[train_idx], X_red[train_idx],
                                 family=sm.families.Gaussian()).fit()
                    mu_test = mod.predict(X_red[test_idx])
                    fold_devs.append(np.sum((y[test_idx] - mu_test) ** 2))
                dev_red[rep] = np.mean(fold_devs)

            mean_red = np.mean(dev_red)
            std_red  = np.std(dev_red, ddof=1)
            if mean_full < (mean_red - threshold_z * std_red):
                sig_counts[j] += 1

    all_props.append(sig_counts / n_neurons if n_neurons > 0 else np.zeros(len(var_names)))
    iter_names.append(f'iter{it}')

df_props = pd.DataFrame(all_props, index=iter_names, columns=var_names)
print(df_props)
print(df_props.mean())