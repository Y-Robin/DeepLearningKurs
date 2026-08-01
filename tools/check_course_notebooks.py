"""Prüft die redaktionellen Mindeststandards der Kursnotebooks."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_ROOT = ROOT / "notebooks"
SETUP_TAG = "course-repository-setup"
REPOSITORY = "Y-Robin/DeepLearningKurs"
FORBIDDEN_META = re.compile(r"\b(?:bewusst|absichtlich|diesmal|dieses\s+Mal|extra)\b", re.IGNORECASE)
LOCAL_PATH = re.compile(
    r"(?:[A-Za-z]:[\\/](?:Users|Dokumente und Einstellungen)[\\/]|"
    r"/(?:Users|home)/[^/\s]+/|OneDrive[\\/])",
    re.IGNORECASE,
)


def source_text(cell: dict) -> str:
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def main() -> int:
    errors: list[str] = []
    notebooks = sorted(NOTEBOOK_ROOT.rglob("*.ipynb"))

    for path in notebooks:
        relative = path.relative_to(ROOT)
        try:
            notebook = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative}: ungültiges Notebook ({exc})")
            continue

        cells = notebook.get("cells", [])
        if notebook.get("nbformat") != 4 or notebook.get("nbformat_minor", 0) < 5:
            errors.append(f"{relative}: Notebook-Format unterstützt keine stabilen Zell-IDs")
        encoded_path = quote(relative.as_posix(), safe="/")
        expected_colab_url = (
            "https://colab.research.google.com/github/"
            f"{REPOSITORY}/blob/main/{encoded_path}"
        )
        if not cells or expected_colab_url not in source_text(cells[0]):
            errors.append(f"{relative}: Colab-Link fehlt in der ersten Zelle")

        setup_cells = [
            cell
            for cell in cells
            if SETUP_TAG in cell.get("metadata", {}).get("tags", [])
        ]
        if len(setup_cells) != 2:
            errors.append(f"{relative}: erwartet zwei Repository-Setup-Zellen, gefunden {len(setup_cells)}")

        for index, cell in enumerate(cells):
            text = source_text(cell)
            if not cell.get("id"):
                errors.append(f"{relative}, Zelle {index}: stabile Zell-ID fehlt")
            if cell.get("cell_type") == "markdown" and FORBIDDEN_META.search(text):
                errors.append(f"{relative}, Zelle {index}: redaktionelle Meta-Formulierung gefunden")

            # Der standardisierte Colab-Pfad ist portabel und daher ausgenommen.
            inspected = text.replace("/content/drive/MyDrive", "")
            if LOCAL_PATH.search(inspected):
                errors.append(f"{relative}, Zelle {index}: lokaler Benutzerpfad gefunden")

            for output in cell.get("outputs", []):
                rendered = json.dumps(output, ensure_ascii=False)
                if LOCAL_PATH.search(rendered.replace("/content/drive/MyDrive", "")):
                    errors.append(f"{relative}, Zelle {index}: lokaler Pfad in gespeicherter Ausgabe")

            if cell.get("cell_type") == "code":
                if cell.get("outputs"):
                    errors.append(f"{relative}, Zelle {index}: gespeicherte Ausgabe nicht bereinigt")
                if cell.get("execution_count") is not None:
                    errors.append(f"{relative}, Zelle {index}: Execution-Count nicht bereinigt")

    if errors:
        print("Notebook-Prüfung fehlgeschlagen:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"{len(notebooks)} Notebooks erfüllen die Kursstandards.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
