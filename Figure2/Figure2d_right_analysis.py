import numpy as np
import pandas as pd
import os
from scipy.stats import norm, chi2
from scipy.optimize import minimize

#config
folder_path = "D:/data_forpaper_0731/"
keywords = ['results_20250219_repeat_proposed_softplus_lr0.05_q20_iter']
exclude_word = 'none'
csv_files = [f for f in os.listdir(folder_path)
             if f.endswith('.csv') and all(k in f for k in keywords) and exclude_word not in f]
print("CSV file number:", len(csv_files))

def psychometric_func(x, threshold, sigma, lambda1, lambda2):
    return lambda1 + (1 - lambda1 - lambda2) * norm.cdf(x, loc=threshold, scale=sigma)

def neg_log_likelihood_full(params, x, choice):
    threshold, sigma, lambda1, lambda2 = params
    p = psychometric_func(x, threshold, sigma, lambda1, lambda2)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return -np.sum(choice * np.log(p) + (1 - choice) * np.log(1 - p))

def neg_log_likelihood_reduced(params, x, choice):
    threshold_shared, sigma, lambda1, lambda2 = params
    p = psychometric_func(x, threshold_shared, sigma, lambda1, lambda2)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return -np.sum(choice * np.log(p) + (1 - choice) * np.log(1 - p))

initial_params_list_full = [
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
initial_params_list_reduced = [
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

default_bounds_full = [(0, 1), (1e-9, 1 - 1e-9)]
default_bounds_reduced = [(0, 1), (1e-9, 1 - 1e-9)]

for file in csv_files:
    print("Processing:", file)
    data = pd.read_csv(os.path.join(folder_path, file))
    data.reset_index(drop=True, inplace=True)

    n_trials = 500
    n_blocks = data.shape[0] // n_trials

    for block in range(n_blocks):
        block_data = data.iloc[block * n_trials:(block + 1) * n_trials].copy().reset_index(drop=True)
        block_data['prevState'] = block_data['State'].shift(1)
        block_data['prevAction'] = block_data['Action'].shift(1)
        block_data = block_data.dropna(subset=['prevState']).reset_index(drop=True)

        branch0 = block_data[block_data['prevState'] == 0]
        branch1 = block_data[block_data['prevState'] == 1]
        if branch0.empty or branch1.empty:
            continue

        def empirical_bounds(branch):
            p_low = np.mean(branch[branch['Stimuli'] == 0]['Action'] == 1) if not branch[branch['Stimuli'] == 0].empty else 0.0
            p_high = np.mean(branch[branch['Stimuli'] == 1]['Action'] == 1) if not branch[branch['Stimuli'] == 1].empty else 1.0
            return (p_low, p_high)

        p_low_0, p_high_0 = empirical_bounds(branch0)
        p_low_1, p_high_1 = empirical_bounds(branch1)

        bounds_full_branch0 = default_bounds_full + [(0, p_low_0), (0, 1 - p_high_0)]
        bounds_full_branch1 = default_bounds_full + [(0, p_low_1), (0, 1 - p_high_1)]

        def fit_full(x, y, bounds):
            best_nll = np.inf
            best_params = None
            for init in initial_params_list_full:
                res = minimize(neg_log_likelihood_full, init, args=(x, y),
                               method='L-BFGS-B', bounds=bounds)
                if res.fun < best_nll:
                    best_nll = res.fun
                    best_params = res.x
            return best_nll, best_params

        x0 = branch0['Stimuli'].values
        y0 = branch0['Action'].values.astype(int)
        nll_full_0, params_full_0 = fit_full(x0, y0, bounds_full_branch0)

        x1 = branch1['Stimuli'].values
        y1 = branch1['Action'].values.astype(int)
        nll_full_1, params_full_1 = fit_full(x1, y1, bounds_full_branch1)

        x_combined = np.concatenate([x0, x1])
        y_combined = np.concatenate([y0, y1])
        lambda1_bound = (0, min(p_low_0, p_low_1))
        lambda2_bound = (0, min(1 - p_high_0, 1 - p_high_1))
        bounds_reduced_combined = default_bounds_reduced + [lambda1_bound, lambda2_bound]

        best_nll_reduced = np.inf
        for init in initial_params_list_reduced:
            res = minimize(neg_log_likelihood_reduced, init, args=(x_combined, y_combined),
                           method='L-BFGS-B', bounds=bounds_reduced_combined)
            if res.fun < best_nll_reduced:
                best_nll_reduced = res.fun
                best_params_reduced = res.x

        LR = 2 * (best_nll_reduced - (nll_full_0 + nll_full_1))
        p_value = 1 - chi2.cdf(LR, df=1)

        threshold0 = params_full_0[0]
        threshold1 = params_full_1[0]

        if (p_value < 0.01) and (threshold0 > threshold1):
            print(block+1)
            break
