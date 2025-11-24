import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

base_dir = "D:/data_forpaper_0731"

keywords = {
    "repeat": "20250219_repeat_proposed_softplus_lr0.05_q20_iter",
    "zigzag": "20250219_zigzag_proposed_softplus_lr0.05_q20_iter"
}

iters = list(range(1, 11))
weight_key = 'rnn.W_rec.weight'
bin_size = 500

def softplus_inverse(h):
    return np.log(np.exp(h) - 1)

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def compute_local_jacobian(h, W_rec):
    z = softplus_inverse(h)
    d = sigmoid(z)
    D = np.diag(d)
    J = D @ W_rec
    return J

def process_iteration(keyword_base, itr):
    path = f"{keyword_base}{itr}"
    weight_file = os.path.join(base_dir, f"weights_per_step_{path}.npy")
    activation_file = os.path.join(base_dir, f"hx_{path}.csv")
    
    try:
        weights_per_step = np.load(weight_file, allow_pickle=True)
        activation_per_step = pd.read_csv(activation_file)
        activation_per_step = np.array(activation_per_step)
    except FileNotFoundError:
        print(f"File not found for iter {itr}: {weight_file} or {activation_file}")
        return None

    weight_all = []
    for step_weights in weights_per_step:
        if weight_key in step_weights:
            weight_all.append(step_weights[weight_key])
        else:
            weight_all.append(np.nan)
    weight_all = np.array(weight_all)

    num_trials_activation = activation_per_step.shape[0] // 3
    activation_trials = activation_per_step.reshape(num_trials_activation, 3, activation_per_step.shape[1])

    spectral_radii = np.zeros(num_trials_activation)
    for i in range(num_trials_activation):
        h1 = activation_trials[i, 0]
        h2 = activation_trials[i, 1]
        h3 = activation_trials[i, 2]
        W_rec_trial = weight_all[i]
        J1 = compute_local_jacobian(h1, W_rec_trial)
        J2 = compute_local_jacobian(h2, W_rec_trial)
        J3 = compute_local_jacobian(h3, W_rec_trial)
        J_total = J3 @ J2 @ J1
        eigenvals = np.linalg.eigvals(J_total)
        spectral_radii[i] = np.max(np.abs(eigenvals))
    return spectral_radii

results = {}
for condition, keyword_base in keywords.items():
    condition_results = []
    print(f"Processing condition: {condition}")
    for itr in iters:
        spec_rad = process_iteration(keyword_base, itr)
        if spec_rad is not None:
            condition_results.append(spec_rad)
    if len(condition_results) > 0:
        results[condition] = np.array(condition_results)
    else:
        print(f"No valid data for condition {condition}.")

aggregated = {}
for condition, data in results.items():
    n_iter = data.shape[0]
    mean_spec = np.mean(data, axis=0)
    std_spec = np.std(data, axis=0, ddof=0)
    sem_spec = std_spec / np.sqrt(n_iter)
    aggregated[condition] = {"mean": mean_spec, "sem": sem_spec, "n_iter": n_iter}

bin_size = 500
any_key = next(iter(aggregated))
num_points = aggregated[any_key]["mean"].shape[0]
bins = np.arange(0, num_points + 1, bin_size)

plot_data = {}
for condition, agg in aggregated.items():
    mean_spec = agg["mean"]
    sem_spec = agg["sem"]
    bin_means = []
    bin_sems = []
    for i in range(len(bins) - 1):
        s, e = bins[i], bins[i+1]
        bin_means.append(np.mean(mean_spec[s:e]))
        bin_sems.append(np.mean(sem_spec[s:e]))
    plot_data[condition] = {
        "bin_means": np.array(bin_means),
        "bin_sems": np.array(bin_sems)
    }

x_axis = bins[:-1]

custom_colors = {
    "repeat": (58/255, 174/255, 73/255),
    "zigzag": (226/255, 8/255, 129/255)
}

plt.figure(figsize=(10, 6))
for condition, data in plot_data.items():
    mean_vals = data["bin_means"]
    sem_vals = data["bin_sems"]
    plt.fill_between(x_axis, mean_vals - sem_vals, mean_vals + sem_vals,
                     alpha=0.2, color=custom_colors[condition], label=f"{condition} ± SEM")
    plt.plot(x_axis, mean_vals, linestyle='-', color=custom_colors[condition], label=f"{condition} mean")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
