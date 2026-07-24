"""DQN-Agent und Trainingsfunktionen für die Vektorbeobachtung von Snake."""

from __future__ import annotations

import random
from collections import deque
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Deque, Dict, List, Optional, Tuple

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


Transition = Tuple[np.ndarray, int, float, np.ndarray, bool]


@dataclass
class DQNConfig:
    hidden_size: int = 128
    gamma: float = 0.97
    learning_rate: float = 5e-4
    batch_size: int = 128
    replay_capacity: int = 30_000
    warmup_steps: int = 600
    target_update_interval: int = 250
    epsilon_start: float = 1.0
    epsilon_end: float = 0.03
    epsilon_decay: float = 0.992


class QNetwork(nn.Module):
    def __init__(self, state_size: int, action_size: int, hidden_size: int):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(state_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, action_size),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.layers(x)


class ReplayBuffer:
    def __init__(self, capacity: int):
        self.memory: Deque[Transition] = deque(maxlen=int(capacity))

    def add(self, transition: Transition) -> None:
        self.memory.append(transition)

    def sample(self, batch_size: int):
        batch = random.sample(self.memory, batch_size)
        states, actions, rewards, next_states, dones = zip(*batch)
        return (
            np.asarray(states, dtype=np.float32),
            np.asarray(actions, dtype=np.int64),
            np.asarray(rewards, dtype=np.float32),
            np.asarray(next_states, dtype=np.float32),
            np.asarray(dones, dtype=np.float32),
        )

    def __len__(self) -> int:
        return len(self.memory)


class DQNAgent:
    def __init__(
        self,
        state_size: int,
        action_size: int,
        config: Optional[DQNConfig] = None,
        device: Optional[str] = None,
        seed: int = 42,
    ):
        self.state_size = int(state_size)
        self.action_size = int(action_size)
        self.config = config or DQNConfig()
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))

        random.seed(seed)
        np.random.seed(seed)
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)

        self.online = QNetwork(
            self.state_size, self.action_size, self.config.hidden_size
        ).to(self.device)
        self.target = QNetwork(
            self.state_size, self.action_size, self.config.hidden_size
        ).to(self.device)
        self.target.load_state_dict(self.online.state_dict())
        self.target.eval()
        self.optimizer = torch.optim.Adam(
            self.online.parameters(), lr=self.config.learning_rate
        )
        self.replay = ReplayBuffer(self.config.replay_capacity)
        self.learning_steps = 0

    def act(self, state: np.ndarray, epsilon: float = 0.0) -> int:
        if np.random.random() < epsilon:
            return int(np.random.randint(self.action_size))
        state_tensor = torch.as_tensor(
            state, dtype=torch.float32, device=self.device
        ).unsqueeze(0)
        with torch.no_grad():
            return int(self.online(state_tensor).argmax(dim=1).item())

    def remember(
        self,
        state: np.ndarray,
        action: int,
        reward: float,
        next_state: np.ndarray,
        done: bool,
    ) -> None:
        self.replay.add(
            (
                np.asarray(state, dtype=np.float32),
                int(action),
                float(reward),
                np.asarray(next_state, dtype=np.float32),
                bool(done),
            )
        )

    def learn(self) -> Optional[float]:
        minimum = max(self.config.batch_size, self.config.warmup_steps)
        if len(self.replay) < minimum:
            return None

        states, actions, rewards, next_states, dones = self.replay.sample(
            self.config.batch_size
        )
        states_t = torch.as_tensor(states, device=self.device)
        actions_t = torch.as_tensor(actions, device=self.device).unsqueeze(1)
        rewards_t = torch.as_tensor(rewards, device=self.device)
        next_states_t = torch.as_tensor(next_states, device=self.device)
        dones_t = torch.as_tensor(dones, device=self.device)

        q_values = self.online(states_t).gather(1, actions_t).squeeze(1)
        with torch.no_grad():
            # Double DQN: Online-Netz wählt, Target-Netz bewertet.
            next_actions = self.online(next_states_t).argmax(dim=1, keepdim=True)
            next_q = self.target(next_states_t).gather(1, next_actions).squeeze(1)
            targets = rewards_t + self.config.gamma * (1.0 - dones_t) * next_q

        loss = F.smooth_l1_loss(q_values, targets)
        self.optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(self.online.parameters(), max_norm=5.0)
        self.optimizer.step()

        self.learning_steps += 1
        if self.learning_steps % self.config.target_update_interval == 0:
            self.target.load_state_dict(self.online.state_dict())
        return float(loss.item())

    def save(self, path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(
            {
                "state_size": self.state_size,
                "action_size": self.action_size,
                "config": asdict(self.config),
                "online_state_dict": self.online.state_dict(),
                "target_state_dict": self.target.state_dict(),
                "optimizer_state_dict": self.optimizer.state_dict(),
                "learning_steps": self.learning_steps,
            },
            path,
        )
        return path

    @classmethod
    def load(cls, path, device: Optional[str] = None) -> "DQNAgent":
        path = Path(path)
        map_location = torch.device(
            device or ("cuda" if torch.cuda.is_available() else "cpu")
        )
        try:
            checkpoint = torch.load(path, map_location=map_location, weights_only=False)
        except TypeError:  # Kompatibilität mit älteren PyTorch-Versionen.
            checkpoint = torch.load(path, map_location=map_location)
        agent = cls(
            state_size=checkpoint["state_size"],
            action_size=checkpoint["action_size"],
            config=DQNConfig(**checkpoint["config"]),
            device=str(map_location),
        )
        agent.online.load_state_dict(checkpoint["online_state_dict"])
        agent.target.load_state_dict(checkpoint["target_state_dict"])
        agent.optimizer.load_state_dict(checkpoint["optimizer_state_dict"])
        agent.learning_steps = int(checkpoint.get("learning_steps", 0))
        agent.online.eval()
        return agent


def train_snake(
    env,
    agent: DQNAgent,
    episodes: int = 500,
    seed: int = 42,
    verbose_every: int = 50,
) -> List[Dict[str, float]]:
    """Trainiert den Agenten und liefert eine Zeile Metriken pro Episode."""
    history: List[Dict[str, float]] = []
    epsilon = agent.config.epsilon_start

    for episode in range(1, int(episodes) + 1):
        state = env.reset(seed=seed + episode)
        episode_return = 0.0
        losses: List[float] = []

        while True:
            action = agent.act(state, epsilon=epsilon)
            next_state, reward, terminated, truncated, info = env.step(action)
            done = terminated or truncated
            agent.remember(state, action, reward, next_state, done)
            loss = agent.learn()
            if loss is not None:
                losses.append(loss)
            state = next_state
            episode_return += reward
            if done:
                break

        history.append(
            {
                "episode": float(episode),
                "return": float(episode_return),
                "score": float(info["score"]),
                "steps": float(info["steps"]),
                "epsilon": float(epsilon),
                "loss": float(np.mean(losses)) if losses else np.nan,
            }
        )
        epsilon = max(
            agent.config.epsilon_end,
            epsilon * agent.config.epsilon_decay,
        )

        if verbose_every and episode % verbose_every == 0:
            recent = history[-min(verbose_every, len(history)) :]
            mean_score = np.mean([row["score"] for row in recent])
            mean_return = np.mean([row["return"] for row in recent])
            print(
                f"Episode {episode:4d}/{episodes} | "
                f"Score {mean_score:5.2f} | Return {mean_return:7.2f} | "
                f"Epsilon {epsilon:.3f}"
            )
    return history


def evaluate_agent(
    env_factory,
    agent: DQNAgent,
    episodes: int = 30,
    seed: int = 10_000,
) -> List[Dict[str, float]]:
    results: List[Dict[str, float]] = []
    agent.online.eval()
    for episode in range(int(episodes)):
        env = env_factory(seed + episode)
        state = env.reset(seed=seed + episode)
        episode_return = 0.0
        while True:
            action = agent.act(state, epsilon=0.0)
            state, reward, terminated, truncated, info = env.step(action)
            episode_return += reward
            if terminated or truncated:
                break
        results.append(
            {
                "return": float(episode_return),
                "score": float(info["score"]),
                "steps": float(info["steps"]),
            }
        )
    return results
