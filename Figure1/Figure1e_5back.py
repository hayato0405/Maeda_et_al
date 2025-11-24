import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LogisticRegressionCV

trial_per_episode = 100  
num_last_episodes = 25
file_range = range(20)  

all_model_coefs = {}  
all_model_cv_Cs = {}  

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
    
    X_list = []  
    y_list = [] 
    
    for ep in range(num_last_episodes):
        episode_data = data_episodes[ep] 
        states = episode_data[:, 0]
        actions = episode_data[:, 1] + 1  
        rewards = episode_data[:, 2]
        
        for t in range(5, trial_per_episode):

            y_list.append(1 if actions[t] == 1 else 0)
            
            predictors = []
            for lag in range(1, 6):
                idx = t - lag
                if idx >= 0:
                    sign = 1 if actions[idx] == 1 else -1
                    if states[idx] == actions[idx]:
                        if rewards[idx] == 1:
                            cr = sign
                            co = 0
                        else:
                            cr = 0
                            co = sign
                        ur = 0
                        uo = 0
                    else:
                        if rewards[idx] == 1:
                            ur = sign
                            uo = 0
                        else:
                            ur = 0
                            uo = sign
                        cr = 0
                        co = 0
                    predictors.extend([cr, co, ur, uo])
                else:
                    predictors.extend([0, 0, 0, 0])
            X_list.append(predictors)
    
    X = np.array(X_list) 
    y = np.array(y_list)  
    
    lr_cv = LogisticRegressionCV(
        Cs=np.logspace(-4, 4, 10),
        cv=5,
        penalty='l1',
        solver='liblinear',
        scoring='neg_log_loss',
        fit_intercept=True,
        max_iter=1000,
        refit=True
    )
    
    lr_cv.fit(X, y)
    
    coef_with_bias = np.concatenate([lr_cv.intercept_, lr_cv.coef_.flatten()])
    all_model_coefs[file_name] = coef_with_bias
    all_model_cv_Cs[file_name] = lr_cv.C_[0]
    
    print(f"File: {file_name}")
    print(f"Selected regularization C: {lr_cv.C_[0]}")
    print("Intercept:", lr_cv.intercept_[0])
    print("Coefficients (20 variables):")
    print(lr_cv.coef_.flatten())

if not all_model_coefs:
    print("No models were fitted.")
else:
    coef_array = np.array(list(all_model_coefs.values()))  
    mean_bias = np.mean(coef_array[:, 0])
    mean_coefs = np.mean(coef_array[:, 1:], axis=0)  
    std_coefs = np.std(coef_array[:, 1:], axis=0, ddof=1)
    
    print("\n=== Overall Average Coefficients ===")
    print("Average Bias (Intercept):", mean_bias)
    
    cr_coefs = [mean_coefs[(lag-1)*4 + 0] for lag in range(1, 6)]
    co_coefs = [mean_coefs[(lag-1)*4 + 1] for lag in range(1, 6)]
    ur_coefs = [mean_coefs[(lag-1)*4 + 2] for lag in range(1, 6)]
    uo_coefs = [mean_coefs[(lag-1)*4 + 3] for lag in range(1, 6)]
    
    cr_std = [std_coefs[(lag-1)*4 + 0] for lag in range(1, 6)]
    co_std = [std_coefs[(lag-1)*4 + 1] for lag in range(1, 6)]
    ur_std = [std_coefs[(lag-1)*4 + 2] for lag in range(1, 6)]
    uo_std = [std_coefs[(lag-1)*4 + 3] for lag in range(1, 6)]
    
    x = np.array([5, 4, 3, 2, 1])
    cr_coefs = np.array(cr_coefs)[::-1]
    co_coefs = np.array(co_coefs)[::-1]
    ur_coefs = np.array(ur_coefs)[::-1]
    uo_coefs = np.array(uo_coefs)[::-1]
    
    cr_std = np.array(cr_std)[::-1]
    co_std = np.array(co_std)[::-1]
    ur_std = np.array(ur_std)[::-1]
    uo_std = np.array(uo_std)[::-1]
    
    plt.figure(figsize=(8, 6))
    
    plt.errorbar(x, cr_coefs, yerr=cr_std, marker='o', label='Common & Reward (CR)', 
                 color='blue', linestyle='-', capsize=5)
    
    plt.errorbar(x, co_coefs, yerr=co_std, marker='o', label='Common & Omission (CO)', 
                 color='blue', linestyle='--', capsize=5)
    
    plt.errorbar(x, ur_coefs, yerr=ur_std, marker='o', label='Uncommon & Reward (UR)', 
                 color='red', linestyle='-', capsize=5)
    
    plt.errorbar(x, uo_coefs, yerr=uo_std, marker='o', label='Uncommon & Omission (UO)', 
                 color='red', linestyle='--', capsize=5)
    
    plt.xlabel('Lag (trials ago)')
    plt.ylabel('Average Coefficient')
    plt.title('Average L1-Regularized GLM Coefficients across Models')
    plt.legend()
    plt.xticks(x)
    plt.tick_params(axis='both', which='both', direction='in')
    plt.grid(False)
    plt.show()
