import gymnasium as gym
from stable_baselines3 import PPO
from reward_wrapper import TimePenaltyWrapper

# Create env and wrap it
env = gym.make("LunarLander-v3")
env = TimePenaltyWrapper(env, penalty=0.01)

# Train
model = PPO("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)
model.save("lander_shaped")

env.close()
print("Training complete!")