from models import Animal
import storage
"""Lógica de negócio: registar, listar, atualizar e apagar animais."""

def registar(nome, especie, raca, idade) -> Animal:
    """Cria e guarda um novo animal, validando os dados.

    Raises:
        ValueError: se algum campo estiver vazio ou a idade for inválida.
    """
    nome, especie, raca = nome.strip(), especie.strip(), raca.strip()
    if not nome or not especie or not raca:
        raise ValueError("Nome, espécie e raça não podem estar vazios.")
    try:
        idade = int(idade)
    except (TypeError, ValueError):
        raise ValueError("A idade tem de ser um número inteiro.")
    if idade < 0:
        raise ValueError("A idade não pode ser negativa.")

    animais = storage.carregar()
    novo_id = max((a["id"] for a in animais), default=0) + 1
    animal = Animal(novo_id, nome, especie, raca, idade)
    animais.append(animal.to_dict())
    storage.guardar(animais)
    return animal


def listar() -> list[dict]:
    """Devolve todos os animais."""
    return storage.carregar()

CAMPOS_EDITAVEIS = ("nome", "especie", "raca", "idade", "estado_saude")
def atualizar(id_animal, campo, valor) -> bool:
    """Atualiza um campo de um animal.

    Returns:
        True se atualizou, False se o animal não existir.

    Raises:
        ValueError: se o campo não for editável ou o valor for inválido.
    """
    if campo not in CAMPOS_EDITAVEIS:
        raise ValueError(f"Campo inválido: {campo}")

    if campo == "idade":
        try:
            valor = int(valor)
        except (TypeError, ValueError):
            raise ValueError("A idade tem de ser um número inteiro.")
        if valor < 0:
            raise ValueError("A idade não pode ser negativa.")
    else:
        valor = str(valor).strip()
        if not valor:
            raise ValueError("O valor não pode estar vazio.")

    animais = storage.carregar()
    for a in animais:
        if a["id"] == id_animal:
            a[campo] = valor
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