"""Kleine Snake-Umgebung für Tag 16.

Der Agent sieht ausschließlich zehn numerische Merkmale:

* relative x/y-Distanz zum Apfel,
* freie Distanz nach oben, rechts, unten und links,
* aktuelle Bewegungsrichtung als One-Hot-Vektor.

Das RGB-Bild dient nur der Darstellung und wird in diesem Beispiel ausdrücklich
nicht an den Agenten übergeben.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np


Position = Tuple[int, int]


@dataclass
class SnakeConfig:
    width: int = 10
    height: int = 10
    cell_size: int = 24
    max_steps: int = 500
    max_steps_without_apple: int = 120


class SnakeGame:
    """Snake mit relativen Aktionen: 0=geradeaus, 1=rechts, 2=links."""

    ACTION_NAMES = {0: "geradeaus", 1: "rechts", 2: "links"}
    DIRECTIONS: Tuple[Position, ...] = (
        (0, -1),   # oben
        (1, 0),    # rechts
        (0, 1),    # unten
        (-1, 0),   # links
    )
    OBSERVATION_NAMES = (
        "apfel_dx",
        "apfel_dy",
        "frei_oben",
        "frei_rechts",
        "frei_unten",
        "frei_links",
        "richtung_oben",
        "richtung_rechts",
        "richtung_unten",
        "richtung_links",
    )

    def __init__(self, config: Optional[SnakeConfig] = None, seed: int = 42):
        self.config = config or SnakeConfig()
        if self.config.width < 6 or self.config.height < 6:
            raise ValueError("Breite und Höhe müssen mindestens 6 betragen.")
        self.rng = np.random.default_rng(seed)
        self.snake: List[Position] = []
        self.direction_index = 1
        self.apple: Position = (0, 0)
        self.score = 0
        self.steps = 0
        self.steps_without_apple = 0
        self.terminated = False
        self.truncated = False
        self.reset(seed=seed)

    @property
    def observation_size(self) -> int:
        return len(self.OBSERVATION_NAMES)

    @property
    def action_size(self) -> int:
        return len(self.ACTION_NAMES)

    @property
    def head(self) -> Position:
        return self.snake[0]

    def reset(self, seed: Optional[int] = None) -> np.ndarray:
        if seed is not None:
            self.rng = np.random.default_rng(seed)
        center_x = self.config.width // 2
        center_y = self.config.height // 2
        self.direction_index = 1
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.score = 0
        self.steps = 0
        self.steps_without_apple = 0
        self.terminated = False
        self.truncated = False
        self._spawn_apple()
        return self.observation()

    def _spawn_apple(self) -> bool:
        occupied = set(self.snake)
        free_cells = [
            (x, y)
            for y in range(self.config.height)
            for x in range(self.config.width)
            if (x, y) not in occupied
        ]
        if not free_cells:
            return False
        self.apple = free_cells[int(self.rng.integers(len(free_cells)))]
        return True

    def _inside(self, position: Position) -> bool:
        x, y = position
        return 0 <= x < self.config.width and 0 <= y < self.config.height

    def _free_distance(self, direction: Position) -> float:
        """Normierte Zahl freier Zellen bis Wand oder eigenem Körper."""
        x, y = self.head
        dx, dy = direction
        occupied = set(self.snake[1:])
        free = 0
        while True:
            x += dx
            y += dy
            if not self._inside((x, y)) or (x, y) in occupied:
                break
            free += 1
        return free / float(max(self.config.width, self.config.height) - 1)

    def observation(self) -> np.ndarray:
        head_x, head_y = self.head
        apple_x, apple_y = self.apple
        direction_one_hot = np.zeros(4, dtype=np.float32)
        direction_one_hot[self.direction_index] = 1.0
        features = [
            (apple_x - head_x) / float(self.config.width - 1),
            (apple_y - head_y) / float(self.config.height - 1),
            *(self._free_distance(direction) for direction in self.DIRECTIONS),
            *direction_one_hot.tolist(),
        ]
        return np.asarray(features, dtype=np.float32)

    @staticmethod
    def _manhattan(a: Position, b: Position) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def step(self, action: int):
        if self.terminated or self.truncated:
            raise RuntimeError("Episode beendet. Vor dem nächsten Schritt reset() aufrufen.")
        if int(action) not in self.ACTION_NAMES:
            raise ValueError("Aktion muss 0 (geradeaus), 1 (rechts) oder 2 (links) sein.")

        turn = {0: 0, 1: 1, 2: -1}[int(action)]
        self.direction_index = (self.direction_index + turn) % 4
        dx, dy = self.DIRECTIONS[self.direction_index]
        old_head = self.head
        new_head = (old_head[0] + dx, old_head[1] + dy)
        grows = new_head == self.apple

        # Beim normalen Schritt verschwindet das letzte Schwanzfeld gleichzeitig.
        collision_body = self.snake if grows else self.snake[:-1]
        collision = not self._inside(new_head) or new_head in collision_body
        self.steps += 1
        self.steps_without_apple += 1

        if collision:
            self.terminated = True
            info = self._info(reason="Kollision")
            return self.observation(), -10.0, True, False, info

        old_distance = self._manhattan(old_head, self.apple)
        self.snake.insert(0, new_head)

        if grows:
            self.score += 1
            self.steps_without_apple = 0
            reward = 10.0
            if not self._spawn_apple():
                self.terminated = True
                reward += 25.0
        else:
            self.snake.pop()
            new_distance = self._manhattan(new_head, self.apple)
            if new_distance < old_distance:
                reward = 0.10
            elif new_distance > old_distance:
                reward = -0.12
            else:
                reward = -0.01

        self.truncated = (
            self.steps >= self.config.max_steps
            or self.steps_without_apple >= self.config.max_steps_without_apple
        )
        reason = "Zeitlimit" if self.truncated else ("Spielfeld gefüllt" if self.terminated else "")
        return self.observation(), reward, self.terminated, self.truncated, self._info(reason)

    def _info(self, reason: str = "") -> Dict[str, object]:
        return {
            "score": self.score,
            "length": len(self.snake),
            "steps": self.steps,
            "reason": reason,
        }

    def render_array(self) -> np.ndarray:
        """Gibt ein RGB-Bild zurück; keine GUI und kein pygame nötig."""
        cell = self.config.cell_size
        height = self.config.height * cell
        width = self.config.width * cell
        image = np.full((height, width, 3), 20, dtype=np.uint8)

        # Dezentes Raster.
        image[::cell, :, :] = 42
        image[:, ::cell, :] = 42

        apple_x, apple_y = self.apple
        self._paint_cell(image, (apple_x, apple_y), (230, 60, 60), inset=4)
        for position in reversed(self.snake[1:]):
            self._paint_cell(image, position, (45, 165, 85), inset=3)
        self._paint_cell(image, self.head, (120, 235, 115), inset=2)
        return image

    def _paint_cell(
        self,
        image: np.ndarray,
        position: Position,
        color: Tuple[int, int, int],
        inset: int,
    ) -> None:
        x, y = position
        cell = self.config.cell_size
        y0, y1 = y * cell + inset, (y + 1) * cell - inset
        x0, x1 = x * cell + inset, (x + 1) * cell - inset
        image[y0:y1, x0:x1] = color


def random_rollout(seed: int = 42, max_steps: int = 100) -> Dict[str, float]:
    """Kleine Basislinie und zugleich schneller Smoke-Test der Umgebung."""
    env = SnakeGame(seed=seed)
    rng = np.random.default_rng(seed)
    state = env.reset(seed=seed)
    total_reward = 0.0
    for _ in range(max_steps):
        action = int(rng.integers(env.action_size))
        state, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
        if terminated or truncated:
            break
    return {
        "return": float(total_reward),
        "score": float(info["score"]),
        "steps": float(info["steps"]),
        "observation_size": float(state.size),
    }
