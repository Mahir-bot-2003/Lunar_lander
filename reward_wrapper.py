import gymnasium as gym

class TimePenaltyWrapper(gym.Wrapper):
    def __init__(self, env, penalty=0.01):
        super().__init__(env)
        self.penalty = penalty
    
    def step(self, action):
        observation, reward, terminated, truncated, info = self.env.step(action)
        reward = reward - self.penalty
        return observation, reward, terminated, truncated, info