import os
import glob
import numpy as np
from scipy.io import loadmat
from mouse_usesession import return_analysis_dir_repeat, return_analysis_dir_alternate
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, GridSearchCV
from sklearn.metrics import accuracy_score
from scipy.stats import wilcoxon

target_regions = ["OFC"]
session_count = 0

conds = [(0, 0), (0, 1), (1, 0), (1, 1)]
all_sessions = {cond: [] for cond in conds}

windows = [(-500, 0), (0, 600), (600, 1100)]
window_labels = ['-500~0', '0~600', '600~1100']
prev0_session_vals = {lbl: [] for lbl in window_labels}
prev1_session_vals = {lbl: [] for lbl in window_labels}

time_centers = None

for target_region in target_regions:
    analysis_dirs, depth_def = return_analysis_dir_repeat(target_region)
    #analysis_dirs, depth_def = return_analysis_dir_alternate(target_region)
    for current_dir in analysis_dirs:
        session_count += 1

        spike_folder = os.path.join(current_dir, "spike_ch1")
        spike_files = sorted(glob.glob(os.path.join(spike_folder, "task_spike*.mat")))
        if not spike_files:
            continue
        spike_list = []
        for sf in spike_files:
            mat = loadmat(sf)
            if "spike_mark" in mat:
                spike_list.append(mat["spike_mark"])
        if not spike_list:
            continue
        spike_matrix = np.vstack(spike_list)
        depth_file = os.path.join(current_dir, "depth_spike_20230427.mat")
        if not os.path.isfile(depth_file):
            continue
        depth_mat = loadmat(depth_file)
        spike_depth = depth_mat["spike_depth"].flatten()
        def_vals = depth_mat["def_depth"].flatten()
        if depth_def == 1:
            idx_neurons = np.where(spike_depth < def_vals[0])[0]
        elif depth_def == 2:
            idx_neurons = np.where((spike_depth > def_vals[0]) & (spike_depth < def_vals[1]))[0]
        else:
            idx_neurons = np.arange(spike_matrix.shape[0])
        spike_matrix = spike_matrix[idx_neurons, :]

        frame_files = sorted(glob.glob(os.path.join(current_dir, "task_frame_tokyo*.mat")))
        if not frame_files:
            continue
        frame = loadmat(frame_files[0])
        if "frame_sound" not in frame:
            continue
        onsets = frame["frame_sound"][:, 0].astype(int)

        trials = []
        for i in range(1, len(onsets)):
            s = onsets[i] + 600
            e = s + 500
            if e > spike_matrix.shape[1]:
                continue
            trials.append(spike_matrix[:, s:e])
        if not trials:
            continue
        neuron_data = np.array(trials)
        if neuron_data.shape[1] < 50:
            continue
        neuron_data = neuron_data[39:]

        bpod_files = sorted(glob.glob(os.path.join(current_dir, "Bpod_mat*.mat")))
        if not bpod_files:
            continue
        bpod = loadmat(bpod_files[0])
        choice = bpod["Chosen_side"].flatten()[40:]
        prev_corr = bpod["Correct_side"].flatten()[39:-1]
        prev_choice = bpod["Chosen_side"].flatten()[39:-1]
        curr_corr = bpod["Correct_side"].flatten()[40:]
        valid_idx = np.where(np.isin(choice, [0, 1]))[0]
        if valid_idx.size == 0:
            continue
        X_all = neuron_data[valid_idx].mean(axis=2)
        y_all = choice[valid_idx].astype(int)
        prev_train = prev_corr[valid_idx].astype(int)
        previous_choice = prev_choice[valid_idx].astype(int)
        curr_train = curr_corr[valid_idx].astype(int)

        edges = np.arange(-2000, 1101, 50)
        n_bins = len(edges) - 1
        time_centers = (edges[:-1] + edges[1:]) / 2

        DV_all = np.zeros((len(y_all), n_bins))
        proc_onsets = onsets[40:][valid_idx]

        outer_cv = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)

        for fold, (train_idx, test_idx) in enumerate(outer_cv.split(X_all, y_all)):
            X_train, X_test = X_all[train_idx], X_all[test_idx]
            y_train, y_test = y_all[train_idx], y_all[test_idx]

            param_grid = {'C': [0.01, 0.1, 1, 10, 100]}
            clf = LogisticRegression(solver='liblinear', penalty='l1', max_iter=1000)
            grid = GridSearchCV(clf, param_grid, cv=10, scoring='accuracy')
            grid.fit(X_train, y_train)
            best_model = grid.best_estimator_

            for t in range(n_bins):
                rel_s, rel_e = edges[t], edges[t+1]
                feats = np.zeros((len(test_idx), spike_matrix.shape[0]))
                for j, onset in enumerate(proc_onsets[test_idx]):
                    s = onset + rel_s
                    e = onset + rel_e
                    if 0 <= s < e <= spike_matrix.shape[1]:
                        feats[j] = spike_matrix[:, s:e].mean(axis=1)
                DV_all[test_idx, t] = best_model.decision_function(feats)

            print(f"Fold {fold+1}: best C={grid.best_params_['C']} | test_acc={accuracy_score(y_test, best_model.predict(X_test)):.3f}")

        for c, p in conds:
            dv_list = []
            for pc in [0, 1]:
                mask = (curr_train == c) & (prev_train == p) & (previous_choice == pc)
                if mask.any():
                    dv_list.append(DV_all[mask].mean(axis=0))
            if dv_list:
                dv_avg = np.mean(dv_list, axis=0)
                all_sessions[(c, p)].append(dv_avg)

        window_inds = [np.where((time_centers >= w[0]) & (time_centers <= w[1]))[0] for w in windows]
        for lbl, inds in zip(window_labels, window_inds):
            cond_vals = {}
            for c, p in conds:
                sublist = []
                for pc in [0, 1]:
                    mask = (curr_train == c) & (prev_train == p) & (previous_choice == pc)
                    if mask.any():
                        sublist.append(DV_all[mask].mean(axis=0))
                if sublist:
                    mean_val = np.mean(sublist, axis=0)[inds].mean()
                else:
                    mean_val = float('nan')
                cond_vals[(c, p)] = mean_val
            prev0_session_vals[lbl].append(np.nanmean([cond_vals[(c,p)] for c,p in conds if p==0]))
            prev1_session_vals[lbl].append(np.nanmean([cond_vals[(c,p)] for c,p in conds if p==1]))

plt.figure(figsize=(10, 8))
for cond in conds:
    data = np.array(all_sessions[cond])
    if data.size == 0:
        continue
    mean_trace = data.mean(axis=0)
    sem_trace = data.std(axis=0, ddof=1) / np.sqrt(data.shape[0])
    plt.plot(time_centers, mean_trace, label=f'Curr{cond[0]}_Prev{cond[1]}')
    plt.fill_between(time_centers, mean_trace - sem_trace, mean_trace + sem_trace, alpha=0.3)
plt.axvline(0, linestyle='--')
plt.xlabel('Time from sound onset (ms)')
plt.ylabel('Decoder decision value (mean ± SEM)')
plt.title('Across-session: CurrCorrect * PrevCorrect (Nested CV)')
plt.legend()
plt.tight_layout()
plt.ylim(-2.0, 2.0)
plt.show()

plt.figure(figsize=(8, 8))
box_data = []
all_points = []
for lbl in window_labels:
    diff = np.array(prev1_session_vals[lbl]) - np.array(prev0_session_vals[lbl])
    vals = diff[~np.isnan(diff)]
    box_data.append(vals)
    all_points.append(vals)

bp = plt.boxplot(box_data, labels=window_labels, patch_artist=True, showfliers=False)
rng = np.random.default_rng(0)
for i, vals in enumerate(all_points, start=1):
    if len(vals) == 0:
        continue
    x_jitter = rng.uniform(-0.1, 0.1, size=len(vals))
    plt.scatter(np.full_like(vals, i, dtype=float) + x_jitter, vals, color="black", s=20, alpha=0.7, zorder=3)

plt.ylabel('Difference in mean DV')
plt.title('Session-wise: PrevCorrect Difference by Window (Nested CV)')
plt.ylim(-2.5, 0.5)
#plt.ylim(-0.5, 2.5)
plt.tight_layout()
plt.show()

for lbl in window_labels:
    diff = np.array(prev1_session_vals[lbl]) - np.array(prev0_session_vals[lbl])
    valid = diff[~np.isnan(diff)]
    if valid.size > 0:
        stat, p = wilcoxon(valid)
        print(f"Window {lbl}: stat={stat:.3f}, p-value={p:.3e}")
