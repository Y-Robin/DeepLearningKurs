# DeepLearningKurs

[![Colab-Setup öffnen](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Y-Robin/DeepLearningKurs/blob/main/notebooks/00_colab_setup.ipynb)

Ein deutschsprachiger Kurs für einen umfassenden Einstieg in Deep Learning: von den mathematischen und konzeptionellen Grundlagen bis zur praktischen Entwicklung moderner neuronaler Netze mit Python, TensorFlow/Keras und PyTorch.

## Notebook-Themensets

Die [Übersicht der Notebook-Themensets](notebooks/README.md) führt zu den Beispielen und Übungen für jedes Thema. Im jeweiligen Set geben die Dateinummern eine sinnvolle Reihenfolge vor. Zu manchen Sets gehört ein Notebook `00` für die Einführung oder die Vorbereitung der Daten.

Die [Theorieübungen zu den 17 Kurstagen](notebooks/README.md#theorieübungen-zu-den-17-kurstagen) ergänzen die Übungsnotebooks.

Die ausführbaren Beispiele der ersten Kurswoche enthalten gespeicherte Beispielausgaben mit Tabellen und Diagrammen. Die Ergebnisse können direkt gelesen werden. Führen Sie die Zellen erneut aus, um Modelle zu trainieren, Einstellungen zu ändern und interaktive Regler zu verwenden.

## Kursziel

Der Kurs verbindet Theorie und Praxis. Teilnehmende lernen, Deep Learning innerhalb der Künstlichen Intelligenz und des Maschinellen Lernens einzuordnen, neuronale Netze zu verstehen, eigene Modelle zu implementieren und aktuelle Anwendungen wie Transformer, Large Language Models, Retrieval Augmented Generation und KI-Agenten einzuordnen.

## Inhalte

### Grundlagen

- Einordnung von Deep Learning in Künstliche Intelligenz und Maschinelles Lernen
- Künstliche Neuronen, Aktivierungsfunktionen und Multilayer Perzeptronen
- Tiefe neuronale Netze und Modellarchitekturen
- Lossfunktionen, Backpropagation und Gradientenabstieg
- Hyperparameter, Initialisierungsmethoden und Optimierungsverfahren wie SGD, Momentum und Adam
- Regularisierung, Lernratenanpassung und Modellbewertung

### Spezialisierte Architekturen

- Convolutional Neural Networks für Bildverarbeitung
- Klassifikation, Objekterkennung, Segmentierung und Transfer Learning
- Rekurrente neuronale Netze für Sequenzdaten und Zeitreihen
- Embeddings, Attention-Mechanismen und Transformer-Architekturen
- Large Language Models, Prompting, Fine-Tuning, Retrieval Augmented Generation und KI-Agenten

### Praxis

- Entwicklung eigener Deep-Learning-Modelle mit Python, TensorFlow/Keras und PyTorch
- Training, Evaluation und Analyse anhand realer Datensätze
- Visualisierung von Daten, Trainingsverläufen und Modellergebnissen
- Speicherung, Wiederverwendung und Bewertung von Modellen
- Begleitende Übungen und abschließende Projektarbeit

## Wichtigste Bibliotheken

| Bibliothek | Einsatz im Kurs |
| --- | --- |
| NumPy | Numerische Berechnungen und mehrdimensionale Arrays |
| Pandas | Analyse und Aufbereitung strukturierter Datensätze |
| Matplotlib | Visualisierung von Daten, Trainingsverläufen und Ergebnissen |
| Pillow | Laden, Speichern und Erzeugen einfacher Bilddateien |
| scikit-image | Paketlokale Beispielbilder und Bildtransformationen ohne externe Datensatzdownloads |
| SciPy | Wissenschaftliche Verfahren und Optimierung |
| scikit-learn | Datensplits, Metriken und klassische ML-Hilfsfunktionen |
| Keras 3 | Definition, Training und Evaluation neuronaler Netze mit TensorFlow oder PyTorch als Backend |
| TensorFlow | Tensoren, automatische Differenzierung, eigene Trainingsloops und Datenpipelines mit `tf.data` |
| TensorBoard | Analyse und Monitoring des Trainingsprozesses |
| PyTorch | Tensoren, Autograd, explizite Trainingsloops und CNNs mit einfacher CPU/GPU-Steuerung |
| Torchvision | Bilddaten, Bildtransformationen und vortrainierte Vision-Modelle |
| Gymnasium | Standardisierte Reinforcement-Learning-Umgebungen |
| pygame-ce | Darstellung und Tastatursteuerung des Pong-Spiels in der Reinforcement-Learning-Übung |
| Hugging Face Transformers/Datasets | Transformer-Modelle, LLMs und Datensätze |

## Setup

### Benötigte Werkzeuge

- **GitHub**: Plattform für Repository, Versionsverwaltung, Issues und Abgabe/Review von Kursprojekten. Website: <https://github.com>
- **Git**: Lokales Versionsverwaltungstool für die Arbeit mit GitHub-Repositories. Website/Download: <https://git-scm.com/>
- **Anaconda**: Empfohlen für die Verwaltung der Python-Umgebung. Download: <https://www.anaconda.com/download>
- **Visual Studio Code**: Empfohlene IDE für Notebooks und Python-Code. Download: <https://code.visualstudio.com/download>

Optional hilfreich:

- **GitHub Desktop**: Grafische Oberfläche für GitHub-Workflows. Download: <https://desktop.github.com>

Empfohlene VS-Code-Erweiterungen:

- Python (`ms-python.python`)
- Jupyter (`ms-toolsai.jupyter`)
- Pylance (`ms-python.vscode-pylance`)
- TensorBoard (`ms-toolsai.tensorboard`)
- GitHub Pull Requests (`GitHub.vscode-pull-request-github`)

Die Erweiterungen können in VS Code über den Extensions-Bereich installiert werden oder per Terminal:

```bash
code --install-extension ms-python.python
code --install-extension ms-toolsai.jupyter
code --install-extension ms-python.vscode-pylance
code --install-extension ms-toolsai.tensorboard
code --install-extension GitHub.vscode-pull-request-github
```

### Variante A: pip und venv

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Danach **genau eine** PyTorch-Variante installieren. Für NVIDIA-GPU unter Windows/Linux:

```bash
python -m pip install -r requirements-torch-cu126.txt
```

CPU-only unter Windows/Linux:

```bash
python -m pip install -r requirements-torch-cpu.txt
```

In VS Code kann die virtuelle Umgebung auch direkt über die IDE erstellt werden:

1. Repository-Ordner in VS Code öffnen.
2. `Strg` + `Shift` + `P` drücken.
3. `Python: Create Environment` auswählen.
4. `Venv` auswählen.
5. Den gewünschten Python-Interpreter auswählen.
6. `requirements.txt` auswählen, damit VS Code die Abhängigkeiten direkt installiert.

### Variante B: Anaconda/conda

```bash
conda env create -f environment.yml
conda activate deep-learning-kurs
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Danach **genau eine** PyTorch-Variante installieren. Für NVIDIA-GPU unter Windows/Linux:

```bash
python -m pip install -r requirements-torch-cu126.txt
```

CPU-only unter Windows/Linux:

```bash
python -m pip install -r requirements-torch-cpu.txt
```

## Setup testen

Starte Jupyter und öffne das Setup-Test-Notebook:

```bash
jupyter notebook notebooks/00_setup_test.ipynb
```

Führe in Google Colab zuerst das [Colab-Setup](#google-colab-mit-google-drive-verwenden) aus. Danach kannst du den Setup-Test öffnen.

[![Setup-Test in Colab öffnen](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Y-Robin/DeepLearningKurs/blob/main/notebooks/00_setup_test.ipynb)

## Google Colab mit Google Drive verwenden

1. Öffne das [Colab-Setup-Notebook](https://colab.research.google.com/github/Y-Robin/DeepLearningKurs/blob/main/notebooks/00_colab_setup.ipynb) und führe die Codezelle aus. Erlaube Colab den Zugriff auf Google Drive, wenn du dazu aufgefordert wirst.
2. Beim ersten Lauf lädt die Zelle den Kurs aus GitHub nach **Meine Ablage → DeepLearningKurs**. Bei weiteren Läufen aktualisiert sie einen sauberen `main`-Checkout mit `git pull --ff-only`. Bei lokalen Änderungen oder neuen, unversionierten Dateien überspringt das Setup die Aktualisierung. Mit `UPDATE_EXISTING = False` kannst du das Update ausschalten.
3. Öffne deine Arbeitskopie in Colab über **Datei → Notebook öffnen → Google Drive**. Die Kursnotebooks findest du in **Meine Ablage → DeepLearningKurs → notebooks**. Führe im Kursnotebook zuerst die Zelle **Kurs-Repository verfügbar machen** aus, damit auch relative Pfade zu Kursdateien und Modellen funktionieren.

## Lokal gespeicherte Modelle

Alle Kurs-Sets verwenden den Ordner `saved_models/` im Repo-Stamm für heruntergeladene Modellgewichte und selbst trainierte Checkpoints. Der Ordner wird beim ersten Speichern oder Herunterladen angelegt und von Git ignoriert.

## Lizenz

Dieses Repository steht unter der Apache License 2.0. Details stehen in der Datei `LICENSE`.
