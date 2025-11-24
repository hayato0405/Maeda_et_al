import os
import glob
import numpy as np
from scipy.io import loadmat
from mouse_usesession import return_analysis_dir_repeat, return_analysis_dir_alternate

import warnings
from sklearn.exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)
from sklearn.model_selection import StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pandas as pd

session_count = 0
target_regions = ["AC"]

print("correct")

offset_list = [3500, 3000, 2500, 2000, 1500, 1000, 500]
all_session_results = {offset: [] for offset in offset_list}

for target_region in target_regions:
    print(target_region)
    analysis_dirs, depth_def = return_analysis_dir_repeat(target_region)
    analysis_dirs, depth_def = return_analysis_dir_alternate(target_region)
    for current_dir in analysis_dirs:
        session_count += 1
        spike_folder = os.path.join(current_dir, "spike_ch1")
        spike_files = sorted(glob.glob(os.path.join(spike_folder, "task_spike*.mat")))
        if not spike_files:
            continue
        spike_list = []
        for sf in spike_files:
            mat_data = loadmat(sf)
            if "spike_mark" in mat_data:
                spike_list.append(mat_data["spike_mark"])
        if not spike_list:
            continue
        spike_matrix = np.vstack(spike_list)

        depth_file = os.path.join(current_dir, "depth_spike_20230427.mat")
        if not os.path.isfile(depth_file):
            continue
        depth_data = loadmat(depth_file)
        if "spike_depth" not in depth_data or "def_depth" not in depth_data:
            continue
        spike_depth = depth_data["spike_depth"]
        def_depth = depth_data["def_depth"]
        def_vals = def_depth.flatten() if def_depth.ndim > 1 else def_depth
        if depth_def == 1:
            threshold = def_vals[0]
            neuron_indices = np.where(spike_depth.flatten() < threshold)[0]
        elif depth_def == 2:
            lower = def_vals[0]
            upper = def_vals[1]
            neuron_indices = np.where((spike_depth.flatten() > lower) & (spike_depth.flatten() < upper))[0]
        else:
            neuron_indices = np.arange(spike_matrix.shape[0])
        spike_matrix = spike_matrix[neuron_indices, :]

        frame_files = sorted(glob.glob(os.path.join(current_dir, "task_frame_tokyo*.mat")))
        if not frame_files:
            continue
        frame_file = frame_files[0]
        frame_data = loadmat(frame_file)
        if "frame_sound" not in frame_data or "ave_velocity" not in frame_data:
            continue
        frame_sound = frame_data["frame_sound"]
        ave_velocity = frame_data["ave_velocity"]
        trial_count = frame_sound.shape[0]

        mat_files = sorted(glob.glob(os.path.join(current_dir, "Bpod_mat*.mat")))
        if not mat_files:
            continue
        mat_data = loadmat(mat_files[0])
        if "Chosen_side" not in mat_data or "Correct_side" not in mat_data:
            continue
        choice = mat_data["Chosen_side"][40:]
        correct = mat_data["Correct_side"][40:]
        prior = mat_data["Correct_side"][39:-1]
        previous_choice = mat_data["Chosen_side"][39:-1]

        current_choice = choice.flatten()
        current_correct = correct.flatten()
        previous_correct = prior.flatten()
        previous_choice = previous_choice.flatten()

        valid_idx = np.where(np.isin(previous_choice, [0, 1]))[0]
        if valid_idx.size == 0:
            continue

        current_choice = current_choice[valid_idx].astype(int)
        current_correct = current_correct[valid_idx].astype(int)
        previous_correct = previous_correct[valid_idx].astype(int)
        previous_choice = previous_choice[valid_idx].astype(int)

        outcome = abs(previous_correct - previous_choice)

        for offset in offset_list:
            trial_data_list = []
            for i in range(1, trial_count):
                start_idx = int(frame_sound[i, 0]) - offset
                end_idx = start_idx + 500
                if end_idx > spike_matrix.shape[1] or start_idx < 0:
                    continue
                trial_data_list.append(spike_matrix[:, start_idx:end_idx])

            if not trial_data_list:
                continue

            neuron_data = np.array(trial_data_list)
            try:
                if neuron_data.shape[1] < 50:
                    continue
            except:
                continue
            neuron_data = neuron_data[39:]
            neuron_data = neuron_data[valid_idx, :]
            neuron_data = np.mean(neuron_data, axis=2)

            n_repeats = 100
            subsample_n = 50
            scores_repeats = []
            for rep in range(n_repeats):
                df = pd.DataFrame({
                    'idx': np.arange(len(previous_choice)),
                    'current_correct': previous_choice,
                    'previous_correct': previous_correct
                })
                grouped = df.groupby(['current_correct', 'previous_correct'])
                min_count = grouped.size().min()

                selected_indices = []
                for _, group in grouped:
                    selected_indices.append(
                        np.random.choice(group['idx'], size=min_count, replace=False)
                    )
                selected_indices = np.concatenate(selected_indices)

                X_rep = neuron_data[selected_indices]
                y_rep = outcome[selected_indices]
                #y_rep = previous_correct[selected_indices]
                #y_rep = previous_choice[selected_indices]

                feat_idx_rep = np.random.choice(X_rep.shape[1], subsample_n, replace=False)

                outer_cv = StratifiedKFold(n_splits=10)
                rep_scores = []
                for train_idx, test_idx in outer_cv.split(X_rep[:, feat_idx_rep], y_rep):
                    X_train, y_train = X_rep[train_idx][:, feat_idx_rep], y_rep[train_idx]
                    X_test,  y_test  = X_rep[test_idx][:, feat_idx_rep], y_rep[test_idx]

                    inner_cv = StratifiedKFold(n_splits=10)
                    best_C, best_acc = None, -np.inf
                    for C in [0.01, 0.1, 1, 10, 100]:
                        inner_scores = []
                        for i_train, i_val in inner_cv.split(X_train, y_train):
                            Xt, yt = X_train[i_train], y_train[i_train]
                            Xv, yv = X_train[i_val],   y_train[i_val]
                            clf = LogisticRegression(solver='liblinear', penalty='l1', C=C, max_iter=1000)
                            clf.fit(Xt, yt)
                            inner_scores.append(accuracy_score(yv, clf.predict(Xv)))
                        mean_inner = np.mean(inner_scores)
                        if mean_inner > best_acc:
                            best_acc, best_C = mean_inner, C

                    clf_final = LogisticRegression(solver='liblinear', penalty='l1', C=best_C, max_iter=1000)
                    clf_final.fit(X_train, y_train)
                    rep_scores.append(accuracy_score(y_test, clf_final.predict(X_test)))
                scores_repeats.append(np.mean(rep_scores))

            mean_score = np.mean(scores_repeats)
            all_session_results[offset].append(mean_score) 

for offset in offset_list:
    if all_session_results[offset]:
        print(offset)
        for score in all_session_results[offset]:
            print(f"{score:.3f}")
