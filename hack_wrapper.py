import gymnasium as gym

class HoverRewardWrapper(gym.Wrapper):
    def __init__(self, env, hover_bonus=1.0):
        super().__init__(env)
        self.hover_bonus = hover_bonus
    
    def step(self, action):
        observation, reward, terminated, truncated, info = self.env.step(action)
        
        # Extract tilt and speed from observation
        tilt = observation[4]
        speed = observation[5]
        
        # Check if hovering (upright and slow)
        if abs(tilt) < 0.1 and abs(speed) < 0.1:
            reward = reward + self.hover_bonus
        
        return observation, reward, terminated, truncated, info