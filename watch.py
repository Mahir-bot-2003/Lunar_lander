import gymnasium as gym

env = gym.make("LunarLander-v3", render_mode="human")

obsevation, info = env.reset()

terminated = False
truncated = False

while not (terminated or truncated):
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)

env.close()