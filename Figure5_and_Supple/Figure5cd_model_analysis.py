import os
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


folder_path = "D:/data_forpaper_0731/"

i = 1
#set
repeatnum = []

session_results = {sess+1: [] for sess in range(5)}

for it in range(1, 11):  
    print(f"\n=== Iter {it} ===")

    hx_file     = os.path.join(folder_path, f'hx_20250928_repeat_rollout40_standardRL_LSTM_step8_iter{it}.csv')
    result_file = os.path.join(folder_path, f'results_20250928_repeat_rollout40_standardRL_LSTM_step8_iter{it}.csv')

    hx_raw = pd.read_csv(hx_file).values  
    result = pd.read_csv(result_file).values[:, :2].astype(int) 

    hx_raw = hx_raw[-20000:]
    result = result[-2500:]

    for sess in range(5):
        print(f"Session {sess+1}")
        hx_block = hx_raw[sess*4000:(sess+1)*4000]
        result_block = result[sess*500:(sess+1)*500]

        hx_all = hx_block[np.arange(hx_block.shape[0]) % 8 == (i - 1)]  

        correct = result_block[:, 0]
        choice  = result_block[:, 1]
        outcome = abs(choice - correct)

        prev_correct = correct[:-1]
        prev_choice  = choice[:-1]
        current_correct = correct[1:]
        outcome = outcome[:-1]
        hx = hx_all[1:]

        repeat_scores = []
        for repeat in range(repeatnum):
            combos = [(0, 0), (0, 1), (1, 0), (1, 1)]
            idx_groups = [
                np.where((prev_correct == a) & (prev_choice == b))[0]
                for (a, b) in combos
            ]

            min_n = min(len(idx) for idx in idx_groups)
            balanced_idx = np.concatenate([
                np.random.choice(idx, min_n, replace=False)
                for idx in idx_groups
            ])
            np.random.shuffle(balanced_idx)

            X = hx[balanced_idx]
            y = prev_correct[balanced_idx]

            outer_cv = StratifiedKFold(n_splits=10, shuffle=True, random_state=None)
            inner_cv = StratifiedKFold(n_splits=10, shuffle=True, random_state=None)

            param_grid = {'C': [0.01, 0.1, 1, 10, 100]}
            base_clf = LogisticRegression(
                penalty='l1',
                solver='liblinear',
                max_iter=1000
            )

            test_scores = []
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
                test_scores.append(accuracy_score(y_test, y_pred))

            mean_acc = np.mean(test_scores)
            repeat_scores.append(mean_acc)

        sess_mean = np.mean(repeat_scores)
        sess_std  = np.std(repeat_scores)
        session_results[sess+1].append((it, sess_mean, sess_std))
        print(f" Acc = {sess_mean:.3f} ± {sess_std:.3f}")

for sess, scores in session_results.items():
    print(f"\nSession {sess}")
    for it, m, s in scores:
        print(f"  Iter {it:02d}: {m:.3f}")
