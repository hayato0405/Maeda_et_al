import gym
from gym import spaces
import numpy as np

"""
This env works, but not applicable to gym env. Should be re-written for application.
"""

class Two_step_task(gym.Env):
    def __init__(self):
        super(Two_step_task, self).__init__()

        self.action_space = spaces.Discrete(2)
        self.observation_space = spaces.Discrete(2)
        self.transition_prob = 0.8
        self.reward_prob = 0.9
        self.reward_transition_prob = 0.025
        self.state = 0 
        self.reward = 0

    def reset(self):
        self.state = 0
        self.reward = 0
        self.reward_prob = np.random.choice([0.1, 0.9])

        return self.state, self.reward

    def step(self, action=None):

        #first-stage (decision)
        if self.state == 0:
            if action == 0:
                if np.random.uniform() < self.transition_prob:
                    self.state = 1
                else:
                    self.state = 2
            
            elif action == 1:
                if np.random.uniform() < self.transition_prob:
                    self.state = 2
                else:
                    self.state = 1
            
            self.reward = 0

        #second-stage                 
        elif self.state == 1 or self.state == 2:
            if self.state == 1:
                if np.random.uniform() < self.reward_prob:
                    self.reward = 1
                else:
                    self.reward = 0

            elif self.state == 2:
                if np.random.uniform() < self.reward_prob:
                    self.reward = 0
                else:
                    self.reward = 1
            
            self.state = 0
            if np.random.uniform() < self.reward_transition_prob:
                self.reward_prob = 1 - self.reward_prob
        
        return self.state, self.reward