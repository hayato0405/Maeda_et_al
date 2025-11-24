import numpy as np

weight_key = 'rnn.W_rec.weight'
#weight_key = 'rnn.W_in.weight'
#weight_key = 'q_net_output.weight'
#weight_key = 'q_net_hidden.weight'
base_dir = "D:/data_forpaper_0731"

conditions = ["repeat", "zigzag"]
iterations = range(1, 11)

ratio_dict = {cond: [] for cond in conditions}

for cond in conditions:
    for iter_num in iterations:
        path = f"20250219_{cond}_proposed_softplus_lr0.05_q20_iter{iter_num}"
        weight_file = f"{base_dir}/weights_per_step_{path}.npy"
        
        try:
            weights_per_step = np.load(weight_file, allow_pickle=True)
        except Exception as e:
            print(f"Error loading {weight_file}: {e}")
            continue
        
        weight_all = [step[weight_key] for step in weights_per_step if weight_key in step]
        weight_all = np.array(weight_all)

        ratios = []
        for t in range(len(weight_all)-1):
            num = np.linalg.norm(weight_all[t+1] - weight_all[t], 'fro')
            denom = np.linalg.norm(weight_all[t], 'fro')
            ratios.append((num / denom))
        
        session_ratio = np.mean(ratios)
        ratio_dict[cond].append(session_ratio)
        print(f"Condition: {cond}, Iteration: {iter_num}, Mean Relative Change: {session_ratio}")

diff_list = [(z - r) for z, r in zip(ratio_dict["zigzag"], ratio_dict["repeat"])]

print("\n=== zigzag - repeat per session ===")
for i, d in enumerate(diff_list, 1):
    print(f"Iteration {i}: {d:.6f}")
