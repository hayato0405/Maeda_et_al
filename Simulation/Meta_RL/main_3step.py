import datetime
import pandas as pd
import numpy as np
import torch
import torch.optim as optim
import matplotlib.pyplot as plt

from env_3step import HMMTask
from model import A2CLSTM, A2CLoss

def save_data(df, save_dir, file_prefix, extension='.csv'):
    filename = f"{save_dir}{file_prefix}_{current_date}_{param_name}{extension}"
    if extension == '.csv':
        df.to_csv(filename, index=False)
    elif extension == '.pth':
        torch.save(agent.state_dict(), filename)
    elif extension == '.png':
        plt.savefig(filename + '.png')
    elif extension == '.npy':
        np.save(filename, df)
    else:
        raise ValueError("Unsupported file extension")
    print(f"Saved to {filename}")

for i in range(10):
    iter = i + 1

    save_dir = "D:/data_forpaper_0731/"
    #choose task
    task = "zigzag_perturb"

    if task == "neutral":
        transition_prob = 0.5
        pretrain = True
    elif task == "repeat":
        transition_prob = 0.2
        pretrain = False
    elif task == "repeattest":
        transition_prob = 0.2
        pretrain = False
    elif task == "zigzag":
        transition_prob = 0.9
        pretrain = False
    elif task == "zigzagtest":
        transition_prob = 0.8
        pretrain = False
    elif task == "zigzag_perturb":
        transition_prob = 0.8
        pretrain = False
    elif task == "repeat_perturb":
        transition_prob = 0.2
        pretrain = False

    num_episodes = 5
    learning_rate = 0.0005
    discount_factor = 0.5
    n_trials_per_episode = 500
    n_steps_per_trial = 3
    rollout_length = 30
    input_dim = 4
    action_dim = 2
    hidden_dim = 100
    a2c_value_loss_coef = 0.05
    a2c_entropy_coef = 0.05

    agent = A2CLSTM(input_dim=input_dim, action_dim=action_dim, hidden_dim=hidden_dim, discount_factor=discount_factor)
    env = HMMTask(transition_prob=transition_prob, n_trials_per_episode=n_trials_per_episode, task=task)
    lossfc = A2CLoss(value_loss_coef=a2c_value_loss_coef, entropy_coef=a2c_entropy_coef)
    optimizer = optim.RMSprop(agent.parameters(), lr=learning_rate)
    current_date = datetime.datetime.now().strftime('%Y%m%d')
    param_name = f"{task}_rollout30_standardRL_ep20_iter{iter}"

    if pretrain == False:
        agent.load_state_dict(torch.load(f"D:/data_forpaper_0731/model_20250310_neutral_rollout30_standardRL_ep20_iter{i+1}.pth"))

    states = []
    rewards = []
    actions = []
    stimulies = []
    stimulies_real = []
    hx_list = []
    actor_weight_list = []

    episode_count = 0

    for episode in range(num_episodes):

        episode_count += 1
        if episode_count == 21 and task == "zigzag":
            transition_prob = 0.8

        state, stimuli, mean = env.reset()
        hx = torch.zeros(1, hidden_dim)
        cx = torch.zeros(1, hidden_dim)

        old_action = torch.zeros(1, action_dim)
        old_reward = torch.tensor([[0]], dtype=torch.float32)
        total_reward = 0
        correct_counts = []
        episode_rewards = []
        episode_values = []
        episode_log_probs = []
        episode_entropies = []
        episode_rollouts = [] 

        step_count = 0
        while True:
            hx = hx.detach()
            cx = cx.detach()

            stimuli_tensor = torch.tensor([stimuli], dtype=torch.float32).unsqueeze(0)

            if env.time != 0:
                old_action = torch.zeros(1, action_dim)
                old_reward = torch.tensor([[0]], dtype=torch.float32)

            actor_logits, value, hx, cx = agent(stimuli_tensor, old_action, old_reward, hx, cx)
            action, probs = agent.get_action(actor_logits, temperature=0.2)

            actor_weight_list.append(agent.actor.weight.detach().cpu().numpy().copy())

            next_state, reward, done, next_stimuli, next_mean = env.step(action.item())
            hx_list.append(hx.detach().numpy().squeeze())

            if env.time == 1 and (task == "repeat_perturb" or task == "zigzag_perturb"):
                hx = torch.zeros(1, hidden_dim)

            if env.time == 2:
                stimulies.append(next_mean)
                stimulies_real.append(next_stimuli)

            if env.time == 0:
                states.append(state)
                rewards.append(reward)
                actions.append(action.item())

                episode_rewards.append(reward)
                episode_values.append(value)

                log_prob = torch.log(probs[:, action.item()] + 1e-10)
                entropy = - (probs * torch.log(probs + 1e-10)).sum(1)
                episode_log_probs.append(log_prob)
                episode_entropies.append(entropy)

                if reward == 1:
                    correct_counts.append(1)
                else:
                    correct_counts.append(0)

            old_action = torch.zeros(1, action_dim)
            old_action[0, action.item()] = 1
            old_reward = torch.tensor([[reward]], dtype=torch.float32)

            stimuli = next_stimuli
            state = next_state
            mean = next_mean

            total_reward += reward
            step_count += 1

            if step_count % rollout_length == 0 or done or (step_count >= n_trials_per_episode * n_steps_per_trial):
                rollout_data = {
                    'values': torch.cat(episode_values[-rollout_length:]),
                    'log_probs': torch.cat(episode_log_probs[-rollout_length:]),
                    'entropies': torch.cat(episode_entropies[-rollout_length:]),
                    'rewards': episode_rewards[-rollout_length:],
                    'start_idx': max(len(episode_rewards) - rollout_length, 0),
                    'end_idx': len(episode_rewards)
                }
                episode_rollouts.append(rollout_data)

            if done or (step_count >= n_trials_per_episode * n_steps_per_trial):
                break

        R = 0
        returns = []
        for r in reversed(episode_rewards):
            R = r + discount_factor * R
            returns.insert(0, R)
        returns = torch.tensor(returns, dtype=torch.float32)

        for rollout in episode_rollouts:
            values_tensor = rollout['values']
            log_probs_tensor = rollout['log_probs']
            entropies_tensor = rollout['entropies']

            start_idx = rollout['start_idx']
            end_idx = rollout['end_idx']
            advantages = returns[start_idx:end_idx] - values_tensor

            assert values_tensor.size(0) == (end_idx - start_idx), "Mismatch in tensor sizes"

            loss, policy_loss = lossfc(advantages, log_probs_tensor, entropies_tensor, values_tensor, returns[start_idx:end_idx])

            loss.backward(retain_graph=True)

        max_grad_norm = 0.5
        torch.nn.utils.clip_grad_norm_(agent.parameters(), max_grad_norm)

        if task != "repeattest" and task != "zigzagtest":
            optimizer.step()
        optimizer.zero_grad()

        accuracy = sum(correct_counts) / len(correct_counts) if len(correct_counts) > 0 else 0
        print(f'Episode {episode+1} - Total Reward: {sum(correct_counts)}, Accuracy: {accuracy:.3f}')

        if accuracy > 0.8 and pretrain == True:
            print("break")
            break

    df = pd.DataFrame({
        'State': states,
        'Action': actions,
        'Stimuli': stimulies,
        'Stimuli_real': stimulies_real
    })
    save_data(df, save_dir, file_prefix='results', extension='.csv')
    save_data(None, save_dir, file_prefix='model', extension='.pth')

    hx_df = pd.DataFrame(hx_list, columns=[f'hx_{j}' for j in range(hidden_dim)])
    save_data(hx_df, save_dir, file_prefix='hx', extension='.csv')

    actor_weights_array = np.array(actor_weight_list)
    save_data(actor_weights_array, save_dir, file_prefix='actor_weights', extension='.npy')
