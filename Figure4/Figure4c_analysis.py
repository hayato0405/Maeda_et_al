import os
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, GridSearchCV
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score
import warnings

import os, warnings
os.environ["PYTHONWARNINGS"] = "ignore"
warnings.filterwarnings("ignore")

folder_path = "D:/data_forpaper_0731/"
save_dir = os.path.join(folder_path, "cv_results_svm")
os.makedirs(save_dir, exist_ok=True)

SEED = 0
N_OUTER = 10
N_INNER = 10
N_TRIALS = 100
param_grid = {'C': [0.01, 0.1, 1, 10, 100]}
SAVE_DETAILS = False  

def nested_cv_with_coefs(X, y, *, n_outer=10, n_inner=10, seed=0):

    outer_cv = StratifiedKFold(n_splits=n_outer, shuffle=True, random_state=seed)
    inner_cv = StratifiedKFold(n_splits=n_inner, shuffle=True, random_state=seed)

    base_clf = LinearSVC(
        penalty='l1', dual=False, max_iter=10000, random_state=seed
    )

    test_scores, coefs, best_cs = [], [], []

    for train_idx, test_idx in outer_cv.split(X, y):
        X_train, X_test = X[train_idx], X[test_idx]
        y_train, y_test = y[train_idx], y[test_idx]

        grid = GridSearchCV(
            estimator=base_clf,
            param_grid=param_grid,
            cv=inner_cv,
            scoring='accuracy',
            n_jobs=-1
        )
        grid.fit(X_train, y_train)

        best_model = grid.best_estimator_
        y_pred = best_model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)

        test_scores.append(acc)
        coefs.append(best_model.coef_.ravel().copy())
        best_cs.append(grid.best_params_['C'])

    return test_scores, coefs, best_cs


def cosine_similarity_safe(w1, w2, eps=1e-12):
    n1 = np.linalg.norm(w1)
    n2 = np.linalg.norm(w2)
    if n1 < eps or n2 < eps:
        return np.nan
    return float(np.dot(w1, w2) / (n1 * n2))


def save_coef_table(path, coefs, best_cs):
    n_folds = len(coefs)
    n_feat = coefs[0].shape[0] if n_folds > 0 else 0
    colnames = ['fold', 'C'] + [f'coef_{i}' for i in range(n_feat)]
    rows = []
    for k, (w, c) in enumerate(zip(coefs, best_cs), start=1):
        rows.append([k, c] + list(w))
    df = pd.DataFrame(rows, columns=colnames)
    df.to_csv(path, index=False)

iter_summary_rows = [] 
all_trial_rows = []    

for it in range(1, 11):
    hx_file     = os.path.join(folder_path, f'hx_20250222_neutraltest_initial_proposed_softplus_lr0.05_q20_iter{it}.csv')
    result_file = os.path.join(folder_path, f'results_20250222_neutraltest_initial_proposed_softplus_lr0.05_q20_iter{it}.csv')

    hx_raw = pd.read_csv(hx_file).values[:1500]
    hx_raw = pd.read_csv(hx_file).values[1500:3000]
    hx_raw = pd.read_csv(hx_file).values[3000:4500]
    hx_raw = pd.read_csv(hx_file).values[4500:6000]
    hx_raw = pd.read_csv(hx_file).values[6000:7500]
    hx_all = hx_raw[np.arange(hx_raw.shape[0]) % 3 == 2]     

    result = pd.read_csv(result_file).values[:500, :2].astype(int)
    result = pd.read_csv(result_file).values[500:1000, :2].astype(int)
    result = pd.read_csv(result_file).values[1000:1500, :2].astype(int)
    result = pd.read_csv(result_file).values[1500:2000, :2].astype(int)
    result = pd.read_csv(result_file).values[2000:2500, :2].astype(int)
    correct = result[:, 0] 
    choice  = result[:, 1]
    outcome = np.abs(choice - correct)

    prev_correct    = correct[:-1]
    prev_choice     = choice[:-1]
    current_correct = correct[1:]
    outcome         = outcome[:-1]
    hx              = hx_all[1:]

    trial_metrics = []
    for trial in range(1, N_TRIALS + 1):
        rng = np.random.RandomState(SEED + trial)

        combos = [(0, 0), (0, 1), (1, 0), (1, 1)]
        idx_groups = [np.where((prev_correct == a) & (current_correct == b))[0] for (a, b) in combos]
        min_n = min(len(idx) for idx in idx_groups)
        if min_n == 0:
            trial_metrics.append((np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, 0))
            continue

        balanced_idx = np.concatenate([rng.choice(idx, min_n, replace=False) for idx in idx_groups])
        rng.shuffle(balanced_idx)

        X = hx[balanced_idx]
        y_curr = current_correct[balanced_idx]
        y_prev = prev_correct[balanced_idx]

        curr_scores, curr_coefs, curr_cs = nested_cv_with_coefs(
            X, y_curr, n_outer=N_OUTER, n_inner=N_INNER, seed=SEED + trial
        )

        prev_scores, prev_coefs, prev_cs = nested_cv_with_coefs(
            X, y_prev, n_outer=N_OUTER, n_inner=N_INNER, seed=SEED + trial
        )

        cosines = []
        for k in range(min(len(curr_coefs), len(prev_coefs))):
            cosines.append(cosine_similarity_safe(curr_coefs[k], prev_coefs[k]))
        cosines = np.array(cosines, dtype=float)
        cos_mean = np.nanmean(cosines)
        cos_std  = np.nanstd(cosines)
        cos_nan  = int(np.isnan(cosines).sum())

        if SAVE_DETAILS:
            trial_dir = os.path.join(save_dir, f'iter{it:02d}_trial{trial:03d}')
            os.makedirs(trial_dir, exist_ok=True)

            coef_curr_path = os.path.join(trial_dir, 'coefficients_current_correct.csv')
            coef_prev_path = os.path.join(trial_dir, 'coefficients_prev_correct.csv')
            save_coef_table(coef_curr_path, curr_coefs, curr_cs)
            save_coef_table(coef_prev_path, prev_coefs, prev_cs)

            mean_curr_coef = np.nanmean(np.vstack(curr_coefs), axis=0)
            mean_prev_coef = np.nanmean(np.vstack(prev_coefs), axis=0)
            pd.DataFrame(
                [mean_curr_coef], columns=[f'coef_{i}' for i in range(mean_curr_coef.shape[0])]
            ).to_csv(os.path.join(trial_dir, 'mean_coefficient_current_correct.csv'), index=False)
            pd.DataFrame(
                [mean_prev_coef], columns=[f'coef_{i}' for i in range(mean_prev_coef.shape[0])]
            ).to_csv(os.path.join(trial_dir, 'mean_coefficient_prev_correct.csv'), index=False)

            cos_df = pd.DataFrame({
                'fold': np.arange(1, len(cosines) + 1, dtype=int),
                'cosine_similarity': cosines
            })
            cos_df.loc[len(cos_df)] = ['mean', cos_mean]
            cos_df.loc[len(cos_df)] = ['std',  cos_std]
            cos_df.loc[len(cos_df)] = ['num_nan', cos_nan]
            cos_df.to_csv(os.path.join(trial_dir, 'cosine_over_folds.csv'), index=False)

        acc_curr_mean, acc_curr_std = float(np.mean(curr_scores)), float(np.std(curr_scores))
        acc_prev_mean, acc_prev_std = float(np.mean(prev_scores)), float(np.std(prev_scores))

        trial_metrics.append((
            acc_curr_mean, acc_curr_std, acc_prev_mean, acc_prev_std, cos_mean, cos_std, cos_nan
        ))

        all_trial_rows.append({
            'iter': it,
            'trial': trial,
            'acc_current_mean': acc_curr_mean,
            'acc_current_std':  acc_curr_std,
            'acc_prev_mean':    acc_prev_mean,
            'acc_prev_std':     acc_prev_std,
            'cosine_mean':      cos_mean,
            'cosine_std':       cos_std,
            'cosine_nan_count': cos_nan
        })

    trial_arr = np.array(trial_metrics, dtype=float)
    acc_curr_mean_over_trials = np.nanmean(trial_arr[:, 0])
    acc_curr_std_over_trials  = np.nanstd(trial_arr[:, 0])
    acc_prev_mean_over_trials = np.nanmean(trial_arr[:, 2])
    acc_prev_std_over_trials  = np.nanstd(trial_arr[:, 2])
    cos_mean_over_trials      = np.nanmean(trial_arr[:, 4])
    cos_std_over_trials       = np.nanstd(trial_arr[:, 4])
    cos_nan_sum_over_trials   = int(np.nansum(trial_arr[:, 6]))

    print(f"\n=== Iter {it:02d}")
    print(f"[current_correct]  Nested CV accuracy (trial-avg): {acc_curr_mean_over_trials:.3f} ± {acc_curr_std_over_trials:.3f}")
    print(f"[prev_correct]     Nested CV accuracy (trial-avg): {acc_prev_mean_over_trials:.3f} ± {acc_prev_std_over_trials:.3f}")
    print(f"[cosine(prev vs current) trial平均] mean={cos_mean_over_trials:.4f} ± {cos_std_over_trials:.4f} | NaN={cos_nan_sum_over_trials}")

    iter_summary_rows.append({
        'iter': it,
        'acc_current_mean_meanOverTrials': acc_curr_mean_over_trials,
        'acc_current_mean_stdOverTrials':  acc_curr_std_over_trials,
        'acc_prev_mean_meanOverTrials':    acc_prev_mean_over_trials,
        'acc_prev_mean_stdOverTrials':     acc_prev_std_over_trials,
        'cosine_mean_meanOverTrials':      cos_mean_over_trials,
        'cosine_mean_stdOverTrials':       cos_std_over_trials,
        'cosine_nan_totalOverTrials':      cos_nan_sum_over_trials
    })

for row in iter_summary_rows:
    it = row['iter']
    print(
        f"Iter {it:02d} | "
        f"acc_current={row['acc_current_mean_meanOverTrials']:.3f}±{row['acc_current_mean_stdOverTrials']:.3f} | "
        f"acc_prev={row['acc_prev_mean_meanOverTrials']:.3f}±{row['acc_prev_mean_stdOverTrials']:.3f} | "
        f"cosine_mean={row['cosine_mean_meanOverTrials']:.4f}±{row['cosine_mean_stdOverTrials']:.4f} | "
        f"NaN_total={row['cosine_nan_totalOverTrials']}"
    )

summary_over_iters_df = pd.DataFrame(iter_summary_rows)
summary_over_iters_path = os.path.join(save_dir, "summary_over_iters_trialAveraged.csv")
summary_over_iters_df.to_csv(summary_over_iters_path, index=False)

all_trials_df = pd.DataFrame(all_trial_rows)
all_trials_path = os.path.join(save_dir, "all_trials_raw_results.csv")
all_trials_df.to_csv(all_trials_path, index=False)