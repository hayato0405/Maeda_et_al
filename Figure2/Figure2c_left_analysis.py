import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.optimize import minimize
import os

folder_path = "D:/data_forpaper_0731/"
keywords = ['']

exclude_word = 'none'
csv_files = [f for f in os.listdir(folder_path)
             if f.endswith('.csv') and any(k in f for k in keywords) and exclude_word not in f]
print("Number of CSV files:", len(csv_files))

datas = [pd.read_csv(os.path.join(folder_path, f)) for f in csv_files]
datas = [data.tail(500) for data in datas]

df = pd.concat(datas, ignore_index=True)
df.reset_index(drop=True, inplace=True)
print("Data shape:", df.shape)

def psychometric_func(x, threshold, sigma, lambda1, lambda2):
    return lambda1 + (1 - lambda1 - lambda2) * norm.cdf(x, loc=threshold, scale=sigma)

def neg_log_likelihood(params, x, choice):
    threshold, sigma, lambda1, lambda2 = params
    p = psychometric_func(x, threshold, sigma, lambda1, lambda2)
    p = np.clip(p, 1e-9, 1-1e-9)
    ll = choice * np.log(p) + (1 - choice) * np.log(1 - p)
    return -np.sum(ll)

initial_params_list = [
    [0.5, 0.01, 0.0, 0.0],
    [0.5, 0.1,  0.0, 0.0],
    [0.5, 0.2,  0.0, 0.0],
    [0.5, 0.5,  0.0, 0.0],
    [0.5, 10,   0.0, 0.0],
    [0.5, 0.01, 0.1, 0.1],
    [0.5, 0.1,  0.1, 0.1],
    [0.5, 0.2,  0.1, 0.1],
    [0.5, 0.5,  0.1, 0.1],
    [0.5, 10,   0.1, 0.1]
]

default_bounds = [
    (0, 1),
    (1e-9, 1)
]

n_trials = 500
n_blocks = df.shape[0] // n_trials

all_fit_results = []
predictions_prevState0 = []
predictions_prevState1 = []
x_grid = np.linspace(0, 1, 100)

for i in range(n_blocks):
    block_df = df.iloc[i * n_trials:(i + 1) * n_trials].copy().reset_index(drop=True)
    block_df['prevState'] = block_df['State'].shift(1)
    block_df['prevAction'] = block_df['Action'].shift(1)
    block_df = block_df.dropna(subset=['prevState', 'prevAction']).reset_index(drop=True)
    
    #For neutral condition, use both prevState and prevAction. For repeat/alternate, use only prevState. See Wang et al. 2024.
    branch0 = block_df[(block_df['prevState'] == 0)&(block_df['prevAction'] == 0)]
    branch1 = block_df[(block_df['prevState'] == 1)&(block_df['prevAction'] == 1)]
    
    branch_results = {}
    for branch_name, branch_data in zip(['Branch_prevState_0', 'Branch_prevState_1'], [branch0, branch1]):
        if branch_data.empty:
            print(f"{branch_name} in Block {i+1} is empty. Skipping.")
            continue
        
        x_trial = branch_data['Stimuli'].values
        choice = branch_data['Action'].values.astype(int)
        
        low_trials = branch_data[branch_data['Stimuli'] == 0]
        if not low_trials.empty:
            p_low = np.mean(low_trials['Action'] == 1)
        else:
            p_low = 0.0
        
        high_trials = branch_data[branch_data['Stimuli'] == 1]
        if not high_trials.empty:
            p_high = np.mean(high_trials['Action'] == 1)
        else:
            p_high = 1.0
        
        branch_lapse_bounds = [
            (0, p_low),
            (0, 1 - p_high)
        ]
        branch_param_bounds = default_bounds + branch_lapse_bounds
        
        best_nll = np.inf
        best_params = None
        for init_params in initial_params_list:
            res = minimize(neg_log_likelihood, init_params, args=(x_trial, choice),
                           method='L-BFGS-B', bounds=branch_param_bounds, options={'maxiter': 10000})
            if res.fun < best_nll:
                best_nll = res.fun
                best_params = res.x
        
        branch_results[branch_name] = best_params
        
        y_fit = psychometric_func(x_grid, best_params[0], best_params[1], best_params[2], best_params[3])
        if branch_name == 'Branch_prevState_0':
            predictions_prevState0.append(y_fit)
            y_fit_0 = y_fit
        elif branch_name == 'Branch_prevState_1':
            predictions_prevState1.append(y_fit)
            y_fit_1 = y_fit

            print(np.mean(y_fit_1 - y_fit_0))

    all_fit_results.append(branch_results)

if predictions_prevState0:
    mean_curve_prevState0 = np.mean(np.array(predictions_prevState0), axis=0)
else:
    mean_curve_prevState0 = None

if predictions_prevState1:
    mean_curve_prevState1 = np.mean(np.array(predictions_prevState1), axis=0)
else:
    mean_curve_prevState1 = None

print("Mean difference (prevState1 - prevState0):", np.mean(mean_curve_prevState1 - mean_curve_prevState0))

rates_prev0_list = []
rates_prev1_list = []

for data in datas:
    df_file = data.copy().reset_index(drop=True)
    df_file['prevState'] = df_file['State'].shift(1)
    df_file['prevAction'] = df_file['Action'].shift(1)
    df_file = df_file.dropna(subset=['prevState', 'prevAction']).reset_index(drop=True)
    
    branch0 = df_file[(df_file['prevState'] == 0)& (df_file['prevAction'] == 0)]
    branch1 = df_file[(df_file['prevState'] == 1) & (df_file['prevAction'] == 1)]
    
    if not branch0.empty:
        rates0 = branch0.groupby('Stimuli')['Action'].mean().sort_index()
        rates_prev0_list.append(rates0)
    if not branch1.empty:
        rates1 = branch1.groupby('Stimuli')['Action'].mean().sort_index()
        rates_prev1_list.append(rates1)

if rates_prev0_list:
    df_rates_prev0 = pd.concat(rates_prev0_list, axis=1)
    mean_rates_prev0_emp = df_rates_prev0.mean(axis=1)
    std_rates_prev0_emp = df_rates_prev0.std(axis=1)
else:
    mean_rates_prev0_emp = None

if rates_prev1_list:
    df_rates_prev1 = pd.concat(rates_prev1_list, axis=1)
    mean_rates_prev1_emp = df_rates_prev1.mean(axis=1)
    std_rates_prev1_emp = df_rates_prev1.std(axis=1)
else:
    mean_rates_prev1_emp = None

color_prev0 = (102/255, 194/255, 238/255)
color_prev1 = (215/255, 130/255, 182/255)

plt.figure(figsize=(6, 6))

if mean_curve_prevState0 is not None:
    plt.plot(x_grid, mean_curve_prevState0, color=color_prev0, linewidth=0.5,
             label='Fitted - Previous left (State==0 & Action==0)')
if mean_curve_prevState1 is not None:
    plt.plot(x_grid, mean_curve_prevState1, color=color_prev1, linewidth=0.5,
             label='Fitted - Previous right (State==1 & Action==1)')

if mean_rates_prev0_emp is not None:
    plt.errorbar(mean_rates_prev0_emp.index, mean_rates_prev0_emp.values,
                 yerr=std_rates_prev0_emp.values, fmt='o', color=color_prev0,
                 linewidth=0.5, elinewidth=0.5, capsize=0,
                 label='Empirical - Previous left (State==0 & Action==0)')
if mean_rates_prev1_emp is not None:
    plt.errorbar(mean_rates_prev1_emp.index, mean_rates_prev1_emp.values,
                 yerr=std_rates_prev1_emp.values, fmt='o', color=color_prev1,
                 linewidth=0.5, elinewidth=0.5, capsize=0,
                 label='Empirical - Previous right (State==1 & Action==1)')

plt.xlabel("Stimuli")
plt.ylabel("P(right)")
plt.ylim(0,1)
plt.tick_params(axis='both', which='both', direction='in')
plt.show()
