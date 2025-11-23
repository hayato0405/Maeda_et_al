import torch
import torch.nn as nn
import torch.nn.functional as F

class CT_RNNCell(nn.Module):
    def __init__(self, input_size, hidden_size):
        super(CT_RNNCell, self).__init__()
        self.hidden_size = hidden_size

        self.W_in = nn.Linear(input_size, hidden_size, bias=False)
        self.W_rec = nn.Linear(hidden_size, hidden_size, bias=False)

    def forward(self, x, h_prev):
        sigma = 1e-2 #change or delete
        h_new = F.softplus((self.W_in(x)) + self.W_rec(h_prev)) 
        noise = sigma * torch.randn_like(h_new)
        h_new = h_new + noise
        return h_new

class DQNN(nn.Module): 
    def __init__(self, input_dim=4, action_dim=2, hidden_dim=100, q_hidden_dim=20):
        super(DQNN, self).__init__()

        self.action_dim = action_dim
        self.hidden_dim = hidden_dim
        self.q_hidden_dim = q_hidden_dim

        self.rnn = CT_RNNCell(input_dim, hidden_dim)
        self.q_net_hidden = nn.Linear(hidden_dim, q_hidden_dim, bias=False)
        self.q_net_output = nn.Linear(q_hidden_dim, action_dim, bias=False)

    def forward(self, stimuli, old_action, old_reward, hx=None):

        inputs = torch.cat([stimuli, old_action, old_reward], dim=-1)

        if hx is None:
            hx = torch.zeros(inputs.size(0), self.hidden_dim)

        hx = self.rnn(inputs, hx)
    
        q_hidden = F.softplus(self.q_net_hidden(hx))
        q_values = self.q_net_output(q_hidden)

        return q_values, hx, q_hidden

class DQNLoss(nn.Module):
    def __init__(self):
        super(DQNLoss, self).__init__()

    def forward(self, current_q_values, target_q_values):
        loss = F.mse_loss(current_q_values, target_q_values.detach()) / 2
        return loss

