# 🚀 Training an AI to Land a Rocket

A reinforcement learning project where we train a neural network to pilot a rocket in the Lunar Lander game using PPO and custom reward shaping.

---

## 📖 Table of Contents
- [Overview](#overview)
- [Key Concepts We Learned](#key-concepts-we-learned)
- [How Reinforcement Learning Works](#how-reinforcement-learning-works)
- [Project Files](#project-files)
- [Our Progress](#our-progress)
- [Key Results](#key-results)
- [What's Next](#whats-next)

---

## Overview

**Goal:** Train an AI to land a rocket on a landing pad without crashing.

**The Challenge:**
- The AI gets 8 numbers each frame (position, speed, tilt, etc.)
- It picks one of 4 actions (do nothing, left engine, main engine, right engine)
- It learns from rewards — good moves get points, bad moves lose points
- After thousands of attempts, it figures out how to land

**Why This Matters:**
- Same approach used in real robotics (Tesla's Optimus robot learned to dance through RL)
- Teaches you how AI learning actually works
- Reward shaping is a critical skill — what you reward is what you get

---

## Key Concepts We Learned

### 1. The Environment Loop

Every RL interaction follows this cycle:

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│   reset()  ──→  Get starting observation            │
│       │                                             │
│       ▼                                             │
│   ┌───────────────────────────────────────────┐     │
│   │  Pick an action                           │     │
│   │       │                                   │     │
│   │       ▼                                   │     │
│   │  step(action)  ──→  Get new observation   │     │
│   │       │              Get reward           │     │
│   │       │              Check if done        │     │
│   │       │                                   │     │
│   │       ▼                                   │     │
│   │  Episode over? ──No──→ Repeat ────────────┘     │
│   │       │                                         │
│   │      Yes                                        │
│   │       │                                         │
│   │       ▼                                         │
│   │  close()                                       │
│   └───────────────────────────────────────────┘     │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 2. The 8 Observations

The AI never sees the actual game screen. It only gets 8 numbers:

| # | What It Is | Example |
|---|-----------|---------|
| 1 | Horizontal position | 0.20 (a bit to the right) |
| 2 | Height above pad | 0.90 (still high) |
| 3 | Horizontal speed | -0.10 (drifting left) |
| 4 | Vertical speed | -0.50 (falling) |
| 5 | Tilt angle | 0.05 (nearly upright) |
| 6 | Rotation speed | 0.00 (not spinning) |
| 7 | Left leg contact | 0 (no) |
| 8 | Right leg contact | 0 (no) |

### 3. The 4 Actions

```
Action 0: Do nothing
Action 1: Fire left side engine
Action 2: Fire main engine (upward thrust)
Action 3: Fire right side engine
```

### 4. PPO Algorithm

**PPO = Proximal Policy Optimization**

- The "recipe" that adjusts the neural network's weights
- **Key idea:** Keep each update small so one lucky stretch can't wreck learning
- Think of it like steering a ship with small adjustments, not hard turns

```
Without PPO:  Turn hard left → overshoot → Turn hard right → chaos
With PPO:     Turn slightly → adjust → adjust → smooth learning
```

### 5. Reward Shaping

**What you reward is what you get.**

The AI learns to maximize reward — not to "land the rocket." If your reward is broken, the AI will find ways to exploit it.

**Analogy:** If you pay a student for sitting quietly, they'll sit forever and never learn.

### 6. Reward Hacking

When the AI finds unintended ways to get points:

| Our Reward Rule | AI's Exploit |
|-----------------|--------------|
| +1 per frame hovering | Hover forever, never land |
| +1 per frame upright & slow | Fly off-screen while staying upright |

**Lesson:** Always watch the AI's behavior, not just the score.

### 7. Classes and Wrappers

**Why a class?**
- Fits Gymnasium's required interface (`.step()`, `.reset()`)
- Can store state (`self.penalty`)
- Inherits existing methods from `gym.Wrapper`

**What a wrapper does:**
```
┌─────────────────────────────────────────┐
│  Your Wrapper                           │
│  ┌───────────────────────────────────┐  │
│  │  Original Environment             │  │
│  │  (does the actual physics)       │  │
│  └───────────────────────────────────┘  │
│                                         │
│  Intercepts .step() and modifies reward │
└─────────────────────────────────────────┘
```

---

## How Reinforcement Learning Works

```
     ┌──────────────────────────────────────────────────┐
     │                                                  │
     │   PLAY        →  The AI flies the rocket        │
     │      │                                          │
     │      ▼                                          │
     │   SCORE       →  Each frame gets a reward       │
     │      │                                          │
     │      ▼                                          │
     │   ADJUST      →  PPO nudges the neural network  │
     │      │          toward better actions           │
     │      │                                          │
     │      └──────────→  Repeat thousands of times    │
     │                                                  │
     └──────────────────────────────────────────────────┘
```

---

## Project Files

| File | Purpose | Status |
|------|---------|--------|
| `watch.py` | Watch random actions crash | ✅ Complete |
| `cartpole.py` | Practice loop on simpler game | ✅ Complete |
| `train.py` | Train PPO on Lunar Lander | ✅ Complete |
| `watch_trained.py` | Watch trained AI land | ✅ Complete |
| `reward_wrapper.py` | Add time penalty to reward | ✅ Complete |
| `train_shaped.py` | Train with time penalty | ✅ Complete |
| `watch_shaped.py` | Watch time-penalty AI | ✅ Complete |
| `hack_wrapper.py` | Intentionally break reward | ✅ Complete |
| `train_hack.py` | Train with broken reward | ✅ Complete |
| `watch_hack.py` | Watch the exploit | ✅ Complete |
| `fix_wrapper.py` | Fix the reward (in progress) | 🔄 In Progress |

---

## Our Progress

- [x] **Stage 1: Setup** — Installed Python, Gymnasium, Stable-Baselines3, Box2D
- [x] **Stage 2: Watch it fail** — Random actions crash, learned the environment loop
- [x] **Stage 3: Train it** — PPO learned to land in ~5 minutes
- [x] **Stage 4: Watch it land** — Trained AI lands on the platform
- [x] **Stage 5: Custom rewards** — Built wrappers, experimented with time penalty
- [ ] **Stage 6: Break & fix** — Caused reward hacking, building the fix

---

## Key Results

| Training | Final Score | Notes |
|----------|-------------|-------|
| Original | **58.1** | First landing! |
| Time Penalty | **41.1** | Score lower, episodes longer |
| Hover Hack | N/A | AI flew off-screen (exploit!) |

**Goal:** Average score above 200 (Lunar Lander's "solved" threshold)

**Why scores vary:** Training is random — need multiple runs to judge fairly.

---

## What's Next

1. **Complete `fix_wrapper.py`** — Reward improvement, not position
2. **Retrain** with the fixed reward
3. **Verify** — Watch the AI, confirm it lands reliably
4. **Record a video** of the final result
5. **Experiment** with other reward rules

---

## 🛠️ Setup (If Starting Fresh)

```bash
# Clone/create project folder
cd lunar_lander

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install gymnasium[box2d] stable-baselines3

# Verify installation
python -c "import gymnasium; import stable_baselines3; print('All good!')"
```

**Note:** If Box2D fails with a "swig" error, install SWIG first:
```bash
choco install swig -y  # Run in admin terminal
```

---

## 📚 Resources

- [Stable-Baselines3 Documentation](https://stable-baselines3.readthedocs.io/)
- [Gymnasium Documentation](https://gymnasium.farama.org/)
- [Hugging Face Deep RL Course](https://huggingface.co/learn/deep-rl-course)
- Original PDF: *Training an AI to land a rocket with reward shaping*

---

*Built while learning reinforcement learning — documenting the journey from random crashes to trained landings.* 🌙
