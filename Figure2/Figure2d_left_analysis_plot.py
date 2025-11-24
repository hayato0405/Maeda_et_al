import os 
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm, sem, t, wilcoxon
from scipy.optimize import minimize

folder_path = "D:/data_forpaper_0731/"
keyword_repeat = 'results_20250219_repeat_proposed_softplus_lr0.05_q20_iter'

exclude_word_repeat = 'none'
csv_files1 = [f for f in os.listdir(folder_path) if f.endswith('.csv') and keyword_repeat in f and exclude_word_repeat not in f]

keyword_zigzag = 'results_20250219_zigzag_proposed_softplus_lr0.05_q20_iter'

exclude_word_zigzag = 'none'
csv_files2 = [f for f in os.listdir(folder_path) if f.endswith('.csv') and keyword_zigzag in f and exclude_word_zigzag not in f]

block_size = 500
x = np.array([0, 0.25, 0.45, 0.55, 0.75, 1.0])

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

def fit_psychometric_with_initials(trial_evidence, chosen_side):
    idx_low = (trial_evidence == 0)
    if np.sum(idx_low) > 0:
        p_low = np.mean(chosen_side[idx_low] == 1)
    else:
        p_low = 0.0
        
    idx_high = (trial_evidence == 1)
    if np.sum(idx_high) > 0:
        p_high = np.mean(chosen_side[idx_high] == 1)
    else:
        p_high = 1.0
        
    branch_lapse_bounds = [
        (0, p_low),
        (0, 1 - p_high)
    ]
    
    branch_param_bounds = default_bounds + branch_lapse_bounds
    
    best_params = None
    best_loss = float('inf')
    
    for params in initial_params_list:
        res = minimize(
            neg_log_likelihood,
            x0=params,
            args=(trial_evidence, chosen_side),
            method='L-BFGS-B',
            bounds=branch_param_bounds,
            options={'maxiter': 10000}
        )
        if res.success and res.fun < best_loss:
            best_loss = res.fun
            best_params = res.x
            
    if best_params is None:
        raise ValueError("No valid fit was found.")
    return best_params

datas_repeat = [pd.read_csv(os.path.join(folder_path, f)) for f in csv_files1]
datas_alternate = [pd.read_csv(os.path.join(folder_path, f)) for f in csv_files2]

def calculate_mean_and_ci(data, confidence=0.95):
    n = len(data)
    mean = np.mean(data)
    se = sem(data)
    h = se * t.ppf((1 + confidence) / 2, n - 1)
    return mean, h

def calculate_bias_block(datas):
    all_bias_postcorrect = []
    for data in datas:
        #20 sessions
        data = data[:10000]
        biases = []
        for i in range(data.shape[0] // block_size):
            target_df = data[i * block_size:(i + 1) * block_size]
            df_condition1 = target_df[target_df['State'].shift(1) == 0]
            df_condition2 = target_df[target_df['State'].shift(1) == 1]
            trial_evidence1 = df_condition1['Stimuli'].values
            chosen_side1 = df_condition1['Action'].values
            params1 = fit_psychometric_with_initials(trial_evidence1, chosen_side1)
            trial_evidence2 = df_condition2['Stimuli'].values
            chosen_side2 = df_condition2['Action'].values
            params2 = fit_psychometric_with_initials(trial_evidence2, chosen_side2)
            x_fit = np.linspace(0, 1, 100)
            data1 = psychometric_func(x_fit, params1[0], params1[1], params1[2], params1[3])
            data2 = psychometric_func(x_fit, params2[0], params2[1], params2[2], params2[3])
            bias_postcorrect = np.mean(data2 - data1)
            biases.append(bias_postcorrect)
        all_bias_postcorrect.append(biases)
    return np.array(all_bias_postcorrect)

all_bias_repeat = calculate_bias_block(datas_repeat)
all_bias_alternate = calculate_bias_block(datas_alternate)

mean_repeat = np.mean(all_bias_repeat, axis=0)
mean_alternate = np.mean(all_bias_alternate, axis=0)
sem_repeat = sem(all_bias_repeat, axis=0)
sem_alternate = sem(all_bias_alternate, axis=0)

lower_repeat = mean_repeat - sem_repeat
upper_repeat = mean_repeat + sem_repeat
lower_alternate = mean_alternate - sem_alternate
upper_alternate = mean_alternate + sem_alternate

def add_significance_markers(data, threshold=0.01):
    significant_sessions = []
    for session_idx in range(data.shape[1]):
        session_data = data[:, session_idx]
        stat, p_value = wilcoxon(session_data - 0)
        if p_value < threshold:
            significant_sessions.append(session_idx)
    return significant_sessions

significant_repeat_sessions = add_significance_markers(all_bias_repeat)
significant_alternate_sessions = add_significance_markers(all_bias_alternate)

custom_colors = [(58/255, 174/255, 73/255), (226/255, 8/255, 129/255)]

plt.figure(figsize=(6, 6))
episodes = np.arange(len(mean_repeat))

plt.fill_between(episodes, lower_repeat, upper_repeat, alpha=0.2, label='repeat ± std', color=custom_colors[0])
plt.fill_between(episodes, lower_alternate, upper_alternate, alpha=0.2, label='zigzag ± std', color=custom_colors[1])

plt.plot(episodes, mean_repeat, linestyle='-', label='repeat mean', color=custom_colors[0])
plt.plot(episodes, mean_alternate,  linestyle='-', label='zigzag mean', color=custom_colors[1])

marker_height_repeat = 0.28
marker_height_alternate = 0.26

ax = plt.gca()

for session_idx in significant_repeat_sessions:
    ax.annotate('*', (session_idx, marker_height_repeat),
                color=custom_colors[0], fontsize=32,
                ha='center', va='center')

for session_idx in significant_alternate_sessions:
    ax.annotate('*', (session_idx, marker_height_alternate),
                color=custom_colors[1], fontsize=32,
                ha='center', va='center')

plt.ylim(-0.3, 0.3)
plt.axhline(y=0, c="black", linestyle='--')
plt.tick_params(axis='both', which='both', direction='in')
plt.grid(False)
plt.tight_layout()
plt.show()
