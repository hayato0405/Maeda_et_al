import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

class A2CLSTM(nn.Module):
    def __init__(self, input_dim=3, action_dim=2, hidden_dim=48, discount_factor=0.9):
        super(A2CLSTM, self).__init__()

        self.action_dim = action_dim
        self.hidden_dim = hidden_dim
        self.discount_factor = discount_factor
        
        self.lstm = nn.LSTMCell(input_dim, hidden_dim, bias=False) 
        self.actor = nn.Linear(hidden_dim, action_dim, bias=False)
        self.critic = nn.Linear(hidden_dim, 1, bias=False)

    def forward(self, stimuli, old_action, old_reward, hx=None, cx=None):

        inputs = torch.cat([stimuli, old_action, old_reward], dim=-1)
        if hx is None or cx is None:
            hx = torch.zeros(inputs.size(0), self.hidden_dim).to(inputs.device)
            cx = torch.zeros(inputs.size(0), self.hidden_dim).to(inputs.device)

        hx, cx = self.lstm(inputs, (hx, cx))
        actor_logits = self.actor(hx)
        value = self.critic(hx)

        return actor_logits, value, hx, cx

    def get_action(self, action_prob, temperature=1.0):
        scaled_probs = action_prob / temperature
        probs = nn.functional.softmax(scaled_probs, dim=-1)
        action = probs.multinomial(num_samples=1)

        return action, probs

class A2CLoss(torch.nn.Module):
    def __init__(self, value_loss_coef=0.5, entropy_coef=0.01):
        super(A2CLoss, self).__init__()
        self.value_loss_coef = value_loss_coef
        self.entropy_coef = entropy_coef

    def forward(self, advantages, log_probs, entropies, values, returns):

        value_loss = 0.5 * F.mse_loss(values.squeeze(), returns.detach())
        policy_loss = -(advantages.detach() * log_probs).mean()
        entropy_loss = entropies.mean()
        loss = policy_loss + self.value_loss_coef * value_loss - self.entropy_coef * entropy_loss

        return loss, policy_loss