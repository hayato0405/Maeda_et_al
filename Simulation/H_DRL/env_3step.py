import gym
from gym import spaces
import numpy as np
from scipy.stats import truncnorm

"""
This env works, but not applicable to gym env. Should be re-written for application.
"""

class HMMTask(gym.Env):
    def __init__(self, transition_prob=0.5, n_trials_per_episode=100, task=None, seednum=None):
        super(HMMTask, self).__init__()

        if seednum:
            np.random.seed(seednum)

        self.task = task
        self.action_space = spaces.Discrete(2)
        self.observation_space = spaces.Discrete(2)

        self.transition_prob = transition_prob
        self.state = 0
        self.n_trials_per_episode = n_trials_per_episode
        self.current_trial = 0
        self.time = 0

        if task == "neutral":
            self.lower_mean = [0, 0, 0.2, 0.35]
            self.higher_mean = [0.65, 0.8, 1, 1]
        
        else:
            self.lower_mean = [0, 0, 0.25, 0.45]
            self.higher_mean = [0.55, 0.75, 1, 1]            

    def step(self, action):

        if self.time == 0: #ITI
            self.stimuli, mean = 0, None
            self.time += 1
            self.reward = 0
            done = False

        elif self.time == 1: #Stimulus
            self.stimuli, mean = self.generate_stimuli()
            self.time += 1
            self.reward = 0
            done = False

        elif self.time == 2: #Decision

            self.reward = 1 if action == self.state else 0
            
            self.current_trial += 1
            if self.current_trial >= self.n_trials_per_episode:
                done = True 
                self.current_trial = 0 
            else:
                done = False 
                
            if np.random.uniform() < self.transition_prob:
                self.state = 1 - self.state

            self.stimuli, mean = 0, None
            self.time = 0

        return self.state, self.reward, done, self.stimuli, mean

    def reset(self):
        self.state = np.random.choice([0, 1])
        self.stimuli, mean = self.generate_stimuli()
        return self.state, self.stimuli, mean

    def generate_stimuli(self, std_dev=0.25, lower_bound=0, upper_bound=1):
        if self.state == 0:
            mean = np.random.choice(self.lower_mean)
        else:
            mean = np.random.choice(self.higher_mean)

        a = (lower_bound - mean) / std_dev  
        b = (upper_bound - mean) / std_dev  
        self.stimuli = truncnorm.rvs(a, b, loc=mean, scale=std_dev)

        return self.stimuli, mean