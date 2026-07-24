# Tag 16 – Deep Reinforcement Learning

Tag 16 vergleicht wert- und policybasierte Verfahren und überträgt sie danach
auf ein selbst programmiertes Spiel.

| Datei | Inhalt |
| --- | --- |
| `01_tag_16_cartpole_dqn_reinforce.ipynb` | Trainiert die klassische Pendel-Halteaufgabe `CartPole-v1` mit DQN und einfachem REINFORCE mit nur einem Policy-Netz, speichert beide Modelle und vergleicht die Haltezeit. |
| `02_tag_16_snake_vektor_agent.ipynb` | Führt das eigene Snake-Spiel manuell aus, trainiert einen DQN ausschließlich auf Abständen und Richtung, speichert/lädt das Modell und zeigt einen Testlauf. |
| `snake_game.py` | Spiellogik, Vektorbeobachtung und RGB-Rendering ohne Desktop-Abhängigkeit. |
| `snake_agent.py` | Wiederverwendbarer PyTorch-DQN mit Replay Buffer, Training, Evaluation und Checkpoints. |
| `snake_manual.py` | Manuelle Notebook-Steuerung mit `ipywidgets`, lokal und in Google Colab nutzbar. |
| `Übungen/01_tag_16_uebung_pong_pixel_agent.ipynb` | Freie Aufgabenstellung innerhalb eines fest vorgegebenen Pong-Spiels: Pixelinput, Player gegen Bot, Bot gegen Bot sowie Speichern und Laden. |
| `Übungen/pong_game.py` | Bewusst leere Implementierungsdatei für Pong, pygame-Darstellung, Steuerung und regelbasierten Gegner. |
| `Übungen/pong_agent.py` | Bewusst leere Implementierungsdatei für den bildbasierten PyTorch-Agenten. |

## Installation

Im Projektordner zuerst die Basisumgebung und danach genau eine PyTorch-Variante
installieren:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-torch-cpu.txt
```

Für eine NVIDIA-GPU unter Windows/Linux stattdessen:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-torch-cu126.txt
```

Nur die neue Gymnasium-Abhängigkeit lässt sich auch separat installieren:

```bash
python -m pip install "gymnasium[classic-control]>=1.0,<2.0"
```

Für die Pong-Übung wird pygame-ce verwendet:

```bash
python -m pip install "pygame-ce>=2.5,<3.0"
```

In Google Colab installiert die erste Zelle der Beispielnotebooks nur fehlende
Pakete. Die drei Snake-Python-Dateien werden dort bei Bedarf aus dem Repository
nachgeladen.

## Hinweise zur Laufzeit

- Die voreingestellten Trainingsläufe sind für Lehre und CPU-Nutzung
  dimensioniert, nicht für einen Rekord-Benchmark.
- `FAST_MODE = True` verkürzt beide Beispiele für einen schnellen Funktionstest.
- Für den eigentlichen Vergleich `FAST_MODE = False` setzen und alle Zellen neu
  ausführen.
- Zufallsseeds machen Läufe besser vergleichbar, garantieren bei GPU-Training
  aber keine bitgenau identischen Resultate.
