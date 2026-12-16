"""Manuelle Snake-Steuerung für Jupyter und Google Colab."""

from __future__ import annotations

from typing import Optional

from IPython.display import clear_output, display
from PIL import Image
import ipywidgets as widgets

try:
    from .snake_game import SnakeConfig, SnakeGame
except ImportError:
    from snake_game import SnakeConfig, SnakeGame


class NotebookSnakeController:
    """Button-Steuerung, die kein lokales Tastatur- oder GUI-Backend benötigt."""

    def __init__(self, game: SnakeGame):
        self.game = game
        self.output = widgets.Output()
        self.status = widgets.HTML()
        self.buttons = {
            "oben": widgets.Button(description="↑", layout=widgets.Layout(width="56px")),
            "links": widgets.Button(description="←", layout=widgets.Layout(width="56px")),
            "unten": widgets.Button(description="↓", layout=widgets.Layout(width="56px")),
            "rechts": widgets.Button(description="→", layout=widgets.Layout(width="56px")),
            "reset": widgets.Button(
                description="Neues Spiel",
                button_style="info",
                layout=widgets.Layout(width="120px"),
            ),
        }
        target_directions = {"oben": 0, "rechts": 1, "unten": 2, "links": 3}
        for name, direction_index in target_directions.items():
            self.buttons[name].on_click(
                lambda _, target=direction_index: self._move(target)
            )
        self.buttons["reset"].on_click(self._reset)

        controls = widgets.VBox(
            [
                widgets.HBox([widgets.Label(""), self.buttons["oben"]]),
                widgets.HBox(
                    [
                        self.buttons["links"],
                        self.buttons["unten"],
                        self.buttons["rechts"],
                    ]
                ),
                self.buttons["reset"],
            ]
        )
        self.widget = widgets.HBox(
            [widgets.VBox([self.status, self.output]), controls]
        )

    def _relative_action(self, target_direction: int) -> int:
        difference = (target_direction - self.game.direction_index) % 4
        if difference == 1:
            return 1
        if difference == 3:
            return 2
        # 180-Grad-Wende ist bei Snake nicht erlaubt und wird ignoriert.
        return 0

    def _move(self, target_direction: int) -> None:
        if self.game.terminated or self.game.truncated:
            return
        action = self._relative_action(target_direction)
        _, _, terminated, truncated, info = self.game.step(action)
        self._draw(info.get("reason", "") if terminated or truncated else "")

    def _reset(self, _=None) -> None:
        self.game.reset()
        self._draw()

    def _draw(self, reason: str = "") -> None:
        suffix = f" – Ende: {reason}" if reason else ""
        self.status.value = (
            f"<b>Score:</b> {self.game.score} &nbsp; "
            f"<b>Schritte:</b> {self.game.steps}{suffix}"
        )
        with self.output:
            clear_output(wait=True)
            display(Image.fromarray(self.game.render_array()))

    def show(self) -> "NotebookSnakeController":
        self._draw()
        display(self.widget)
        return self


def launch_manual_game(
    width: int = 10,
    height: int = 10,
    seed: int = 42,
    cell_size: int = 24,
) -> NotebookSnakeController:
    """Startet eine manuell spielbare Notebook-Version und gibt den Controller zurück."""
    try:
        from google.colab import output

        output.enable_custom_widget_manager()
    except ImportError:
        pass

    game = SnakeGame(
        SnakeConfig(width=width, height=height, cell_size=cell_size),
        seed=seed,
    )
    return NotebookSnakeController(game).show()
