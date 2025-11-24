import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
from scipy.stats import wilcoxon
from scipy.stats import sem 

recent_trials = 5
directory = "D:/data_forpaper_0731/"

path_templates = [
    "20250219_repeat_overtrain_proposed_softplus_lr0.05_q20_iter{}", 
    "20250219_zigzag_overtrain_proposed_softplus_lr0.05_q20_iter{}"
]

labels = ["Repeat", "Zigzag"]

rewarded_coefficients_all = {label: [] for label in labels}

for path_template, label in zip(path_templates, labels):
    for i in range(1,11):
        path = path_template.format(i)
        data = pd.read_csv(f"{directory}results_{path}.csv")
        data = data.values
        data = data[-2500:]

        n_sessions = 5
        session_length = 500

        for session in range(n_sessions):
            start_idx = session * session_length
            end_idx = (session + 1) * session_length
            session_data = data[start_idx:end_idx, :]

            state = session_data[:, 0]
            action = session_data[:, 1]
            stimuli = session_data[:, 2]
            action_scale = (action - 0.5) * 2

            observation = stimuli

            rewarded_choice = np.copy(action_scale)
            unrewarded_choice = np.copy(action_scale)
            rewarded_choice[state != action] = 0
            unrewarded_choice[state == action] = 0

            n_trials = len(action)
            rewarded_choice_window = np.zeros((n_trials, recent_trials))
            unrewarded_choice_window = np.zeros((n_trials, recent_trials))
            for j in range(recent_trials, n_trials):
                rewarded_choice_window[j, :] = rewarded_choice[j - recent_trials:j]
                unrewarded_choice_window[j, :] = unrewarded_choice[j - recent_trials:j]

            X = np.column_stack((
                observation[recent_trials - 1:-1],
                rewarded_choice_window[recent_trials:],
                unrewarded_choice_window[recent_trials:]
            ))

            y = action[recent_trials:]
            X_with_constant = sm.add_constant(X)

            model_glm = sm.GLM(y, X_with_constant, family=sm.families.Binomial())
            result = model_glm.fit()

            coefficients = result.params[2:]
            rewarded_coefficients = coefficients[:recent_trials][::-1]

            rewarded_coefficients_all[label].append(rewarded_coefficients)

rewarded_stats = {}
for label in labels:
    coeff_array = np.array(rewarded_coefficients_all[label])
    mean_vals = np.mean(coeff_array, axis=0)
    std_vals = np.std(coeff_array, axis=0)
    n_models = coeff_array.shape[0] // n_sessions
    model_means = np.mean(
        coeff_array.reshape(n_models, n_sessions, -1),
        axis=1
    )
    sem_vals = sem(model_means, axis=0)
    
    p_values = []
    for j in range(recent_trials):
        _, p_val = wilcoxon(coeff_array[:, j])
        p_values.append(p_val)
    
    rewarded_stats[label] = {
        'mean': mean_vals,
        'sem': sem_vals,
        'p_values': np.array(p_values)
    }

trials = np.arange(1, recent_trials + 1)
plt.figure(figsize=(6, 6))

custom_colors = [(58/255, 174/255, 73/255), (226/255, 8/255, 129/255)]

for idx, label in enumerate(labels):
    stats = rewarded_stats[label]
    mean_vals = stats['mean']
    sem_vals = stats['sem']
    p_values = stats['p_values']
    
    line, = plt.plot(trials, mean_vals, label=f'Rewarded Choice (Mean) - {label}', marker='o', linewidth=0.5, color=custom_colors[idx])
    line_color = line.get_color()
    
    plt.fill_between(trials, mean_vals - sem_vals, mean_vals + sem_vals, alpha=0.3, color=line_color)
    
    for x, y_val, p_val in zip(trials, mean_vals, p_values):
        if p_val < 0.01:
            plt.text(x, y_val, '*', fontsize=14, color=line_color,
                     horizontalalignment='center', verticalalignment='bottom')
            
plt.axhline(y=0, color='black', linestyle='--', linewidth=0.8)
plt.grid(False)
plt.tick_params(axis='both', which='both', direction='in')
plt.ylim(-1.5, 1.5)
plt.tight_layout()
plt.show()
