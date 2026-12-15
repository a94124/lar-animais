import json
from pathlib import Path
"""Leitura e escrita dos animais no ficheiro JSON."""
FICHEIRO = Path("data/animais.json")


def carregar() -> list[dict]:
    """Lê os animais do ficheiro JSON."""
    if not FICHEIRO.exists():
        return []
    with open(FICHEIRO, encoding="utf-8") as f:
        return json.load(f)


def guardar(animais: list[dict]) -> None:
    """Guarda os animais no ficheiro JSON."""
    FICHEIRO.parent.mkdir(exist_ok=True)
    with open(FICHEIRO, "w", encoding="utf-8") as f:
        json.dump(animais, f, ensure_ascii=False, indent=2)