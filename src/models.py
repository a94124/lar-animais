from dataclasses import dataclass, asdict
"""Modelos de dados do lar de animais."""

@dataclass
class Animal:
    """Representa um animal do abrigo."""
    id: int
    nome: str
    especie: str
    raca: str
    idade: int
    estado_saude: str = "saudável"

    def to_dict(self) -> dict:
        return asdict(self)