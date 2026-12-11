import gymnasium as gym
from stable_baselines3 import PPO
from hack_wrapper import HoverRewardWrapper

env = gym.make("LunarLander-v3")
env = HoverRewardWrapper(env, hover_bonus=1.0)

model = PPO("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)
model.save("lander_hacked")

env.close()
print("Training complete!")