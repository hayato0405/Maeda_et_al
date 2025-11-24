import numpy as np
import matplotlib.pyplot as plt
import os

trial_per_episode = 100  
num_last_episodes = 25

file_range = range(20)
match_rates_all = { 'C & Reward': [], 'R & Reward': [], 'C & Unreward': [], 'R & Unreward': [] }

def calculate_match_rate(condition, action_match):
    condition_count = np.sum(condition)
    if condition_count == 0:
        return np.nan
    return np.sum(action_match[condition]) / condition_count

for i in file_range:
    #change
    file_name = f"C:/Maeda_et_al_programs/Two_step/data/matrix_new_model_round_{i}_2step.npy"
    if not os.path.exists(file_name):
        print(f"File not found: {file_name}")
        continue

    matrix = np.load(file_name)  
    num_trials = matrix.shape[0]
    episodes_in_file = num_trials // trial_per_episode

    if episodes_in_file < num_last_episodes:
        print(f"Not enough episodes in {file_name}")
        continue

    data = matrix[-(num_last_episodes * trial_per_episode):]
    data_episodes = data.reshape(num_last_episodes, trial_per_episode, 3)

    for ep in range(num_last_episodes):
        episode_data = data_episodes[ep] 
        states = episode_data[:, 0]
        actions = episode_data[:, 1] + 1  
        rewards = episode_data[:, 2]
        
        common = (states[:-1] == actions[:-1])
        rare = (states[:-1] != actions[:-1])
        reward_cond = (rewards[:-1] == 1)
        unreward_cond = (rewards[:-1] == 0)

        next_actions = actions[1:]
        action_match = (actions[:-1] == next_actions)
        
        match_rates_all['C & Reward'].append(calculate_match_rate(common & reward_cond, action_match))
        match_rates_all['R & Reward'].append(calculate_match_rate(rare & reward_cond, action_match))
        match_rates_all['C & Unreward'].append(calculate_match_rate(common & unreward_cond, action_match))
        match_rates_all['R & Unreward'].append(calculate_match_rate(rare & unreward_cond, action_match))

mean_rates = {condition: np.nanmean(rates) for condition, rates in match_rates_all.items()}
std_errors = {condition: np.nanstd(rates, ddof=1) / np.sqrt(len(rates))
              for condition, rates in match_rates_all.items()}

labels = list(mean_rates.keys())
means = [mean_rates[label] for label in labels]
errors = [std_errors[label] for label in labels]

plt.figure(figsize=(6, 6))
plt.bar(labels, means, yerr=errors, capsize=5, color=['orange', 'blue', 'orange', 'blue'])
plt.ylabel('Stay Probability')
plt.ylim(0.4, 1.0)
plt.show()
