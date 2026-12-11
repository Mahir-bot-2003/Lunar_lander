import gymnasium as gym
from stable_baselines3 import PPO

env = gym.make("LunarLander-v3", render_mode="human")
model = PPO.load("lander_hacked", env=env)

observation, info = env.reset()
terminated = False
truncated = False

while not (terminated or truncated):
    action, _ = model.predict(observation)
    observation, reward, terminated, truncated, info = env.step(action)
    print(reward)

env.close()