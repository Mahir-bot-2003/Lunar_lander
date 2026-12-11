import gymnasium as gym
from stable_baselines3 import PPO

# Create environment
env = gym.make("LunarLander-v3")

# Create PPO agent
model = PPO("MlpPolicy", env, verbose=1)

# Train for 100,000 steps
model.learn(total_timesteps=100000)

# Save the model
model.save("Lander")

env.close()
print("Training complete!")