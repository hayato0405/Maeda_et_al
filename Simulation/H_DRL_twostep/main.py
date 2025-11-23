import torch 
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import numpy as np

from env import Two_step_task
from model import DQNLoss, DQNN

np.random.seed(1000)

learning_rate = 0.1
num_episode = 100          
trial_per_episode = 100    
clip = True                

model = DQNN(input_dim=6, action_dim=2, hidden_dim=100, q_hidden_dim=20)

env = Two_step_task()
optimizer = optim.SGD(model.parameters(), lr=learning_rate, weight_decay=1e-1)
lossfc = DQNLoss()

def train(q_value_second_stage, reward):
    loss = lossfc(q_value_second_stage, reward)
    optimizer.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_value_(model.parameters(), clip_value=0.5)
    optimizer.step()

for round_idx in range(10):

    model_weights_path = f"model_weights_last_round_{round_idx}_2step.pt"
    total_action = []
    total_reward = []
    total_state = []
    
    print(f"Training round {round_idx} started")
    
    for episode in range(num_episode):
        state, pre_reward_val = env.reset()
        pre_reward = torch.tensor(pre_reward_val).float().unsqueeze(0).unsqueeze(0) 
        pre_action = torch.zeros(1, 2).float()  
        episode_reward = 0
        hx = torch.zeros(1, model.hidden_dim).float()
        
        for trial in range(trial_per_episode):
            hx = hx.detach()

            stimuli = torch.zeros(1, 3).float()
            stimuli[0, state] = 1.0
            q_values_decision, hx, _ = model(stimuli, pre_action, pre_reward, hx)

            temperature = 0.2
            exp_values = torch.exp(q_values_decision / temperature)
            probs = exp_values / torch.sum(exp_values)
            epsilon = 1e-10
            probs = (probs + epsilon) / (1 + probs.size(1) * epsilon)
            action = probs.squeeze().multinomial(num_samples=1).item()
            selected_action = action  
            
            state, _ = env.step(action)
            total_state.append(state)
            
            pre_action = torch.zeros(1, 2).float()
            pre_action[0, action] = 1.0
            pre_reward = torch.tensor(0).float().unsqueeze(0).unsqueeze(0)
            
            stimuli_second = torch.zeros(1, 3).float()
            stimuli_second[0, state] = 1.0
            q_values_second, hx, _ = model(stimuli_second, pre_action, pre_reward, hx)

            state, reward_val = env.step(action=None)
            reward = torch.tensor(reward_val).float().unsqueeze(0).unsqueeze(0)

            train(q_values_second[:, selected_action], reward)
            episode_reward += reward.item()
            
            pre_action = torch.zeros(1, 2).float()
            pre_reward = reward
            
            total_action.append(selected_action)
            total_reward.append(reward.item())
        
        print(f'Episode {episode+1} reward: {episode_reward - 50}')
    
    total_state = np.array(total_state)
    total_action = np.array(total_action)
    total_reward = np.array(total_reward)
    matrix = np.column_stack((total_state, total_action, total_reward))
    np.save(f"matrix_last_round_{round_idx}_2step.npy", matrix)
    torch.save(model.state_dict(), f"model_weights_last_round_{round_idx}_2step.pt")
