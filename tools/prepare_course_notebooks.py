"""Vereinheitlicht die Jupyter-Notebooks für den Einsatz im Deep-Learning-Kurs.

Das Skript ist idempotent: Ein erneuter Lauf aktualisiert vorhandene Kurszellen,
ohne sie zu duplizieren. Es verändert keine fachlichen Codezeilen.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import quote


REPOSITORY = "Y-Robin/DeepLearningKurs"
ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_ROOT = ROOT / "notebooks"
COLAB_SETUP_NOTEBOOK = NOTEBOOK_ROOT / "00_colab_setup.ipynb"
COLAB_SETUP_URL = f"https://colab.research.google.com/github/{REPOSITORY}/blob/main/notebooks/00_colab_setup.ipynb"
SETUP_TAG = "course-repository-setup"
COMMENT_MARKER = "# Ziel:"
COMMENT_STEPS_MARKER = "# Schritte in dieser Zelle:"

COLAB_BADGE_PATTERN = re.compile(
    r"\[!\[[^\]]*Colab[^\]]*\]\(https://colab\.research\.google\.com/assets/colab-badge\.svg\)\]"
    r"\(https://colab\.research\.google\.com/[^)]+\)\s*",
    flags=re.IGNORECASE,
)

AUTHORING_WORDS = re.compile(r"\b(?:bewusst|absichtlich|diesmal|dieses\s+Mal|extra)\b", re.IGNORECASE)
LOCAL_PATH = re.compile(
    r"(?:[A-Za-z]:[\\/](?:Users|Dokumente und Einstellungen)[\\/]|"
    r"/(?:Users|home)/[^/\s]+/|OneDrive[\\/])",
    re.IGNORECASE,
)


SETUP_MARKDOWN = f"""### Kurs-Repository verfügbar machen

Wenn der Kursordner in Google Drive noch fehlt, führen Sie einmal das [Colab-Setup]({COLAB_SETUP_URL}) aus. Die nächste Zelle bindet Google Drive ein und wechselt in den Kursordner `DeepLearningKurs` unter **Meine Ablage**. Falls Ihr Kursordner anders heißt, passen Sie `DRIVE_FOLDER` an. In einer lokalen Jupyter-Umgebung wird der Kursordner automatisch gesucht.
"""

SETUP_CODE = """# Ziel: Das vollständige Kurs-Repository für Daten, Modelle und Hilfsdateien verfügbar machen.
from pathlib import Path
import os

DRIVE_FOLDER = "DeepLearningKurs"  # Ordnername unter "Meine Ablage" in Google Drive

try:
    # Dieser Import ist nur in Google Colab verfügbar.
    from google.colab import drive
except ImportError:
    drive = None

if drive is not None:
    # Google Drive einbinden und den dort abgelegten Repository-Ordner verwenden.
    drive.mount("/content/drive")
    repository_root = Path("/content/drive/MyDrive") / DRIVE_FOLDER
else:
    # Lokal vom aktuellen Ordner aus nach den eindeutigen Repository-Merkmalen suchen.
    search_locations = (Path.cwd(), *Path.cwd().parents)
    repository_root = next(
        (
            folder
            for folder in search_locations
            if (folder / "requirements.txt").is_file()
            and (folder / "notebooks").is_dir()
        ),
        None,
    )

if repository_root is None or not repository_root.is_dir():
    raise FileNotFoundError(
        "Das Kurs-Repository wurde nicht gefunden. Führen Sie in Colab zuerst "
        "das Colab-Setup aus oder passen Sie DRIVE_FOLDER an. Starten Sie Jupyter "
        "bei lokaler Nutzung im Kursordner."
    )

# Relative Pfade funktionieren ab hier in allen Kursnotebooks identisch.
os.chdir(repository_root)
print("Kurs-Repository eingebunden; relative Pfade sind einsatzbereit.")
"""


def source_text(cell: dict) -> str:
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def set_source(cell: dict, text: str) -> None:
    cell["source"] = text.splitlines(keepends=True)
    if text and cell["source"] and not cell["source"][-1].endswith(("\n", "\r")):
        return


def markdown_cell(text: str, *, tag: str | None = None) -> dict:
    metadata = {"tags": [tag]} if tag else {}
    cell = {"cell_type": "markdown", "metadata": metadata, "source": []}
    set_source(cell, text)
    return cell


def code_cell(text: str, *, tag: str | None = None) -> dict:
    metadata = {"tags": [tag]} if tag else {}
    cell = {
        "cell_type": "code",
        "execution_count": None,
        "metadata": metadata,
        "outputs": [],
        "source": [],
    }
    set_source(cell, text)
    return cell


def colab_badge(path: Path) -> str:
    relative = path.relative_to(ROOT).as_posix()
    encoded = quote(relative, safe="/")
    return (
        "[![In Colab öffnen](https://colab.research.google.com/assets/colab-badge.svg)]"
        f"(https://colab.research.google.com/github/{REPOSITORY}/blob/main/{encoded})"
    )


def clean_markdown(text: str) -> str:
    """Entfernt Redaktionssprache, ohne fachliche Aussagen zu löschen."""

    text = COLAB_BADGE_PATTERN.sub("", text)

    # Hinweise auf die technische Erzeugung einer Musterlösung sind für Teilnehmende
    # irrelevant. Die Kennzeichnung als möglicher Lösungsweg bleibt erhalten.
    text = re.sub(
        r">\s*\*\*Lokale Musterlösung\.\*\*.*?(?=\n\s*\n|\Z)",
        "> **Musterlösung:** Die folgenden Zellen zeigen einen möglichen Lösungsweg.",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )

    text = text.replace("## Bewusste Abgrenzung", "## Abgrenzung")
    text = text.replace(
        "Dieses Notebook bleibt bei Daten. Noch keine Modelle, keine Loss-Funktion, "
        "keine Hyperparameter. Es passt zu den Folien **Eingangsdaten** und bereitet "
        "**überwachtes Lernen** nur über `X` und `y` vor.",
        "Der Fokus liegt auf Eingangsdaten, Sample-Formen, Ausreißern und "
        "Korrelationen. Die Aufteilung in Merkmale `X` und Zielwerte `y` schafft "
        "die Grundlage für überwachtes Lernen.",
    )
    text = text.replace(
        "Dieses Notebook erzeugt ein Bild über die **OpenAI Images API**. Anders als "
        "Stable Diffusion aus Notebook 02 läuft das Modell nicht auf dem eigenen "
        "Rechner, sondern auf der API-Infrastruktur. Dadurch ist kein Modell-Download "
        "nötig, aber jeder Aufruf kann Kosten verursachen.",
        "Die **OpenAI Images API** erzeugt Bilder auf der API-Infrastruktur. Dafür ist "
        "kein lokaler Modell-Download nötig; jeder Generierungsaufruf kann jedoch "
        "Kosten verursachen.",
    )
    text = text.replace(
        "Für dieses Notebook bleibt `MAX_LENGTH=20`, damit jede ID sichtbar und",
        "`MAX_LENGTH=20` hält jede ID sichtbar und",
    )
    text = text.replace("auf der lokalen RTX 3080", "auf dem eigenen Rechner")
    text = text.replace("eigene RTX 3080", "eigene Hardware")
    text = text.replace("mit Ihrer RTX 3080 arbeiten", "mit einer lokalen GPU arbeiten")
    text = text.replace("eine RTX 3080 (10 GB)", "eine GPU mit etwa 10 GB VRAM")
    text = text.replace("einer RTX 3080 (10 GB)", "einer GPU mit etwa 10 GB VRAM")
    text = text.replace("der RTX 3080", "einer GPU mit etwa 10 GB VRAM")
    text = text.replace("Die RTX 3080", "Eine GPU mit etwa 10 GB VRAM")
    text = text.replace("RTX 3080", "GPU mit etwa 10 GB VRAM")
    text = AUTHORING_WORDS.sub("", text)

    # Leerzeichen bereinigen, die durch entfernte Redaktionswörter entstehen.
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r" +([,;:.!?])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def clean_code_environment_notes(text: str) -> str:
    """Bereinigt Redaktionssprache in Kommentaren, ohne Codewerte zu verändern."""

    text = text.replace(
        "# Gute Startwerte für eine RTX 3080 (10 GB):",
        "# Gute Startwerte für eine GPU mit etwa 10 GB VRAM:",
    )
    text = text.replace(
        "# Die RTX 3080 kann SD 1.5 bei 512×512 normalerweise vollständig im VRAM halten.",
        "# Eine GPU mit etwa 10 GB VRAM kann SD 1.5 bei 512×512 meist vollständig im VRAM halten.",
    )
    text = text.replace("Extra-Input", "zusätzlicher Input")

    raw_lines = text.splitlines(keepends=True)
    cleaned_lines = []
    for index, line in enumerate(raw_lines):
        if line.lstrip().startswith("#"):
            ending = "\n" if line.endswith("\n") else ""
            content = line[:-1] if ending else line
            indentation = content[: len(content) - len(content.lstrip())]
            comment = content.lstrip()

            # Eine ältere Skriptversion hatte eingerückte Kommentare auf genau ein
            # Leerzeichen reduziert. Die Einrückung des folgenden Codeelements stellt
            # die Struktur für diese bereits bearbeiteten Dateien wieder her.
            if indentation == " ":
                for following in raw_lines[index + 1 :]:
                    following_content = following.rstrip("\r\n")
                    if not following_content.strip() or following_content.lstrip().startswith("#"):
                        continue
                    indentation = following_content[: len(following_content) - len(following_content.lstrip())]
                    break

            comment = AUTHORING_WORDS.sub("", comment)
            comment = re.sub(r"[ \t]{2,}", " ", comment)
            comment = re.sub(r" +([,;:.!?])", r"\1", comment)
            line = indentation + comment + ending
        cleaned_lines.append(line)
    return "".join(cleaned_lines)


def latest_heading(cells: list[dict], index: int) -> str:
    for cell in reversed(cells[:index]):
        if cell.get("cell_type") != "markdown":
            continue
        for line in reversed(source_text(cell).splitlines()):
            match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
            if match:
                heading = re.sub(r"[*_`]", "", match.group(1)).strip()
                return heading[:90]
    return "den vorherigen Arbeitsschritt"


def code_actions(code: str) -> list[str]:
    """Leitet kurze, fachlich brauchbare Kommentare aus einer Codezelle ab."""

    lowered = code.lower()
    actions: list[str] = []

    def add(condition: bool, description: str) -> None:
        if condition and description not in actions:
            actions.append(description)

    add(bool(re.search(r"(?m)^\s*(?:from\s+\S+\s+import|import\s+)", code)),
        "benötigte Bibliotheken und Bausteine laden")
    add(any(token in lowered for token in ("manual_seed", "random.seed", "np.random.seed", "set_seed", "seed =")),
        "Zufallsquellen für reproduzierbare Ergebnisse festlegen")
    add(any(token in lowered for token in ("read_csv", "load_data", "load_dataset", "datasets.", "imagefolder", "download")),
        "Daten laden und in eine weiterverarbeitbare Form bringen")
    add(any(token in lowered for token in ("train_test_split", "x_train", "train_loader", "dataloader", "dataset.from_")),
        "Trainings-, Validierungs- oder Testdaten vorbereiten")
    add(any(token in lowered for token in ("reshape", "flatten", "transpose", "permute", "normalize", "standardscaler", "tokeniz", "padding")),
        "Tensoren oder Merkmale in die vom Modell erwartete Form überführen")
    add(bool(re.search(r"(?m)^\s*(?:class|def)\s+\w+", code)),
        "wiederverwendbare Funktionen oder Modellbausteine definieren")
    add(any(token in lowered for token in ("sequential(", "nn.module", "keras.model", "tf.keras", "model =", "model=")),
        "die Modellarchitektur aus ihren Schichten zusammensetzen")
    add(any(token in lowered for token in ("optimizer", "loss_fn", "criterion", "compile(")),
        "Loss und Optimierung für das Lernen konfigurieren")
    add(any(token in lowered for token in ("model.fit", ".backward(", "gradienttape", "optimizer.step", "train_step")),
        "Modellparameter anhand der Trainingsdaten aktualisieren")
    add(any(token in lowered for token in ("predict", "evaluate", "no_grad", "model.eval", "confusion_matrix", "classification_report")),
        "Vorhersagen berechnen und die Modellgüte auswerten")
    add(any(token in lowered for token in ("plt.", "matplotlib", "imshow", "plotly", "display(")),
        "Ergebnisse so visualisieren, dass Muster und Fehler erkennbar werden")
    add(any(token in lowered for token in (".save(", "torch.save", "save_model", "load_model", "torch.load")),
        "Modelldaten reproduzierbar speichern oder wieder laden")
    add("assert " in lowered, "Formen und fachliche Erwartungen automatisch prüfen")
    add(bool(re.search(r"(?m)^\s*(?:for|while)\s+", code)),
        "wiederholte Rechenschritte kontrolliert durchlaufen")
    add(bool(re.search(r"(?m)^\s*if\s+", code)),
        "unterschiedliche Daten- oder Laufzeitfälle getrennt behandeln")
    add(any(token in lowered for token in ("dataframe", "pd.", ".head(", ".describe(", "value_counts")),
        "tabellarische Zwischenergebnisse strukturiert prüfen")
    add(any(token in lowered for token in ("print(", "display(", "summary(")),
        "zentrale Zwischenergebnisse für die Kontrolle ausgeben")
    return actions[:6]


def explanatory_block(heading: str, actions: list[str]) -> list[str]:
    lines = [
        f'# Ziel: Den Abschnitt „{heading}“ praktisch umsetzen.',
        COMMENT_STEPS_MARKER,
    ]
    if not actions:
        actions = [
            "Eingaben in geeignete Python-Objekte überführen",
            "die im Abschnitt beschriebene Berechnung ausführen",
            "relevante Zwischenergebnisse zur Kontrolle ausgeben",
        ]
    lines.extend(f"# {number}. {action}." for number, action in enumerate(actions, start=1))
    return lines


def add_explanatory_comments(cells: list[dict], index: int) -> bool:
    cell = cells[index]
    if cell.get("cell_type") != "code":
        return False
    tags = cell.get("metadata", {}).get("tags", [])
    if SETUP_TAG in tags:
        return False

    code = source_text(cell)
    if not code.strip():
        return False

    lines = code.splitlines()
    nonempty = [line for line in lines if line.strip()]
    existing_comments = [line for line in nonempty if line.lstrip().startswith("#")]
    # Gut kommentierte Zellen unverändert lassen. Lange Zellen erhalten auch dann
    # eine Orientierung, wenn bereits einzelne technische Kommentare vorkommen.
    has_generated_comments = COMMENT_MARKER in code
    if (
        not has_generated_comments
        and len(existing_comments) >= 3
        and len(existing_comments) / max(len(nonempty), 1) >= 0.12
    ):
        return False

    heading = latest_heading(cells, index)
    actions = code_actions(code)
    comments = explanatory_block(heading, actions)

    # Bei einem erneuten Lauf nur den zuvor erzeugten Überblick aktualisieren.
    # Bereits vorhandene fachliche Kommentare bleiben dabei unangetastet.
    if has_generated_comments:
        cleaned: list[str] = []
        skipping = False
        for line in lines:
            if line.startswith(COMMENT_MARKER):
                skipping = True
                continue
            if skipping and (
                line == COMMENT_STEPS_MARKER
                or line.startswith("# Ablauf:")
                or re.match(r"^# \d+\. ", line)
            ):
                continue
            if skipping:
                skipping = False
            cleaned.append(line)
        lines = cleaned
        code = "\n".join(lines)

    insertion = "\n".join(comments) + "\n"
    if lines and lines[0].lstrip().startswith("%%"):
        # Cell Magics müssen in Jupyter zwingend in der ersten Zeile stehen.
        code = lines[0] + "\n" + insertion + "\n".join(lines[1:])
    else:
        code = insertion + code
    set_source(cell, code)
    return True


def ensure_setup_cells(cells: list[dict]) -> None:
    setup_indices = [
        index
        for index, cell in enumerate(cells)
        if SETUP_TAG in cell.get("metadata", {}).get("tags", [])
    ]
    if setup_indices:
        markdown_index = setup_indices[0]
        set_source(cells[markdown_index], SETUP_MARKDOWN)
        if len(setup_indices) > 1:
            set_source(cells[setup_indices[1]], SETUP_CODE)
        return

    # Der Link und der fachliche Titel bleiben ganz oben; direkt danach folgt das Setup.
    insert_at = 1 if cells and cells[0].get("cell_type") == "markdown" else 0
    cells[insert_at:insert_at] = [
        markdown_cell(SETUP_MARKDOWN, tag=SETUP_TAG),
        code_cell(SETUP_CODE, tag=SETUP_TAG),
    ]


def process_notebook(path: Path) -> tuple[int, int, int]:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.setdefault("cells", [])

    # Vorhandene Badges aus allen Markdownzellen entfernen, anschließend genau
    # einen korrekten, URL-kodierten Link an den Anfang setzen.
    for cell in cells:
        if cell.get("cell_type") == "markdown":
            set_source(cell, clean_markdown(source_text(cell)))
        elif cell.get("cell_type") == "code":
            set_source(cell, clean_code_environment_notes(source_text(cell)))

    if not cells or cells[0].get("cell_type") != "markdown":
        cells.insert(0, markdown_cell(""))
    first_text = source_text(cells[0]).strip()
    set_source(cells[0], f"{colab_badge(path)}\n\n{first_text}".rstrip())

    if path != COLAB_SETUP_NOTEBOOK:
        ensure_setup_cells(cells)
    comments_added = sum(add_explanatory_comments(cells, index) for index in range(len(cells)))

    # Gespeicherte Resultate können lokale Pfade, Hardware-Namen oder veraltete
    # Messwerte enthalten. Die ausführbaren Plot- und Auswertungszellen bleiben erhalten.
    outputs_removed = 0
    for cell in cells:
        if cell.get("cell_type") != "code":
            continue
        outputs_removed += len(cell.get("outputs", []))
        cell["outputs"] = []
        cell["execution_count"] = None
    notebook.get("metadata", {}).pop("widgets", None)

    notebook.setdefault("metadata", {}).setdefault("colab", {})["include_colab_link"] = True
    notebook["nbformat"] = 4
    notebook["nbformat_minor"] = max(int(notebook.get("nbformat_minor", 0)), 5)
    relative_path = path.relative_to(ROOT).as_posix()
    for index, cell in enumerate(cells):
        if "id" not in cell:
            stable_key = f"{relative_path}:{index}:{cell.get('cell_type', 'cell')}"
            cell["id"] = hashlib.sha1(stable_key.encode("utf-8")).hexdigest()[:12]
    path.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    return len(cells), comments_added, outputs_removed


def main() -> None:
    notebooks = sorted(NOTEBOOK_ROOT.rglob("*.ipynb"))
    total_cells = 0
    total_comments = 0
    total_outputs = 0
    for path in notebooks:
        cells, comments, outputs = process_notebook(path)
        total_cells += cells
        total_comments += comments
        total_outputs += outputs
    print(
        f"{len(notebooks)} Notebooks vereinheitlicht; "
        f"{total_comments} Codezellen mit Erklärungsblöcken aktualisiert "
        f"und {total_outputs} gespeicherte Ausgaben entfernt "
        f"({total_cells} Zellen insgesamt)."
    )


if __name__ == "__main__":
    main()
