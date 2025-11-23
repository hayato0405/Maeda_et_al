import torch
import torch.optim as optim
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import copy
from model import DQNN, DQNLoss
from env_8step import HMMTask
import datetime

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

for i in range(1):
    iter = i + 1

    save_dir = "D:/data_forpaper_0731/"

    training = True
    save_probs = True
    #change
    task = "neutral"

    learning_rate = 0.05
    transition_prob = 0.8
    n_trials_per_episode = 500

    input_dim = 4  
    action_dim = 2
    hidden_dim = 100
    q_hidden_dim = 20

    current_date = datetime.datetime.now().strftime('%Y%m%d')
    param_name = f"{task}_proposed_softplus_8step_lr{learning_rate}_q{q_hidden_dim}_iter{iter}"

    num_episodes = 5

    if task == "neutral":
        transition_prob = 0.5
        num_episodes = 50

    elif task == "repeat": 
        transition_prob = 0.2
        num_episodes = 25

    elif task == "zigzag":
        transition_prob = 0.9
        num_episodes = 20
        
    elif task == "neutraltest" or task == "neutraltest_initial":
        training = False
        num_episodes = 5

    elif task == "repeattest" or task == "zigzagtest":
        training = False
        num_episodes = 5

    env = HMMTask(transition_prob=transition_prob, n_trials_per_episode=n_trials_per_episode, task=task)
    agent = DQNN(input_dim=input_dim, action_dim=action_dim, hidden_dim=hidden_dim, q_hidden_dim=q_hidden_dim)
    lossfc = DQNLoss()
    optimizer = optim.SGD(agent.parameters(), lr=learning_rate, weight_decay=1e-3)

    if task == "neutral" or task == "neutraltest_initial" or task == "directrepeat" or task == "directzigzag":
        pretrain = True
    else:
        pretrain = False
    
    if pretrain == False:
        agent.load_state_dict(torch.load(f"D:/data_forpaper_0731/model_20250928_zigzag_proposed_softplus_8step_3_lr{learning_rate}_q{q_hidden_dim}_iter{i+1}.pth"))

    correct_counts = []
    accuracy_per_ep = []
    advantage_list = []
    correct_states = []
    rewards = []
    actions = []
    stimulies= []
    stimulies_real = []
    hx_list = []
    policy_loss_list = []
    actor_hidden_list = []
    actor_weight_list_pre = []
    actor_weight_list = [] 
    weights_per_step = [] 
    q_hidden_list = []

    probs_per_step = []

    jacobian_per_step = []

    for episode in range(num_episodes):

        state, stimuli, mean = env.reset()
        hx = torch.zeros(1, hidden_dim)

        old_action = torch.zeros(1, action_dim)
        old_action[0, 0] = 1 
        old_reward = torch.tensor([[0]], dtype=torch.float32)
        total_reward = 0
        loss_per_ep = []

        while True:

            stimuli_tensor = torch.tensor([stimuli], dtype=torch.float32).unsqueeze(0)

            if env.time != 0:
                old_action, old_reward = torch.zeros(1, action_dim), torch.tensor([[0]], dtype=torch.float32)
            
            value, hx, q_hidden = agent(stimuli_tensor, old_action, old_reward, hx)
            tempreture = 0.2
            exp_values = torch.exp(value / tempreture)
            probs = exp_values / torch.sum(exp_values)
            epsilon = 1e-10
            probs = (probs + epsilon) / (1 + len(probs) * epsilon)
            action = probs.squeeze().multinomial(num_samples=1).item()

            if save_probs:
                probs_per_step.append(probs.detach().numpy())


            next_state, reward, done, next_stimuli, next_mean = env.step(action)

            hx_list.append(hx.detach().numpy().squeeze())
            q_hidden_list.append(q_hidden.detach().numpy().squeeze())

            if env.time == 6:
                stimulies.append(next_mean)
                stimulies_real.append(next_stimuli)

            next_stimuli_tensor = torch.tensor([next_stimuli], dtype=torch.float32).unsqueeze(0)

            if env.time == 0:
                loss = lossfc(value[:, action], torch.tensor([reward], dtype=torch.float32))

                RPE = torch.tensor([reward], dtype=torch.float32) - value[:, action]
                RPE = RPE.detach().numpy()

                optimizer.zero_grad()
                loss.backward()

                jacobian_dict = {name: param.grad.detach().cpu().numpy().copy() for name, param in agent.named_parameters()}
                jacobian_per_step.append(copy.deepcopy(jacobian_dict))

                torch.nn.utils.clip_grad_norm_(agent.parameters(), max_norm=1.0)

                if training == True:             
                    optimizer.step()

                weight_dict = {name: param.detach().cpu().numpy().copy() for name, param in agent.named_parameters()}
                weights_per_step.append(copy.deepcopy(weight_dict))

                loss_per_ep.append(loss.item())
                hx = hx.detach()
                correct_states.append(state)
                rewards.append(reward)
                actions.append(action)
                advantage_list.append(RPE)

                if reward == 1:  
                    correct_counts.append(1)
                else:
                    correct_counts.append(0)

            old_action = torch.zeros(1, action_dim)
            old_action[0, action] = 1
            old_reward = torch.tensor([[reward]], dtype=torch.float32)

            stimuli = next_stimuli
            state = next_state
            total_reward += reward
            mean = next_mean

            if done:
                break

        if (episode + 1) % 1 == 0:
            accuracy = sum(correct_counts) / len(correct_counts)
            accuracy_per_ep.append(accuracy)

            print(f'Episode {episode+1} - Average Loss: {sum(loss_per_ep)/len(loss_per_ep)}, Total Reward: {sum(correct_counts)}')

            correct_counts = []  

            if accuracy > 0.8 and task == "neutral":
                print("break")
                break

    df = pd.DataFrame({
        'State': correct_states,
        'Action': actions,
        'Stimuli': stimulies,
        'Stimuli_real' : stimulies_real
    })
    save_data(df, save_dir, file_prefix='results', extension='.csv')
    save_data(None, save_dir, file_prefix='model', extension='.pth')

    hx_df = pd.DataFrame(hx_list, columns=[f'hx_{j}' for j in range(hidden_dim)])
    save_data(hx_df, save_dir, file_prefix='hx', extension='.csv')

    q_df = pd.DataFrame(q_hidden_list, columns=[f'q_{j}' for j in range(q_hidden_dim)])
    save_data(q_df, save_dir, file_prefix='q_hidden', extension='.csv')

    policy_loss_array = np.array(policy_loss_list)
    save_data(policy_loss_array, save_dir, file_prefix='policyloss', extension='.npy')

    advantage_array = np.array(advantage_list)
    save_data(advantage_array, save_dir, file_prefix='advantage', extension='.npy')

    save_data(weights_per_step, save_dir, file_prefix='weights_per_step', extension='.npy')

    save_data(jacobian_per_step, save_dir, file_prefix='jacobian_per_step', extension='.npy')

    save_data(probs_per_step, save_dir, file_prefix='probs_per_step', extension='.npy')