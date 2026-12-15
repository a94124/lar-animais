from models import Animal
import storage


def registar(nome, especie, raca, idade) -> Animal:
    """Cria e guarda um novo animal."""
    animais = storage.carregar()
    novo_id = max((a["id"] for a in animais), default=0) + 1
    animal = Animal(novo_id, nome, especie, raca, idade)
    animais.append(animal.to_dict())
    storage.guardar(animais)
    return animal


def listar() -> list[dict]:
    """Devolve todos os animais."""
    return storage.carregar()


def atualizar(id_animal, **campos) -> bool:
    """Atualiza campos de um animal. Devolve False se não existir."""
    animais = storage.carregar()
    for a in animais:
        if a["id"] == id_animal:
            a.update(campos)
            storage.guardar(animais)
            return True
    return False


def apagar(id_animal) -> bool:
    """Remove um animal pelo id."""
    animais = storage.carregar()
    restantes = [a for a in animais if a["id"] != id_animal]
    if len(restantes) == len(animais):
        return False
    storage.guardar(restantes)
    return True