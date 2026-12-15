import pytest
import services


def test_registar_animal_valido():
    animal = services.registar("Rex", "Cão", "Labrador", 3)
    assert animal.id == 1
    assert animal.nome == "Rex"
    assert animal.idade == 3
    assert animal.estado_saude == "saudável"


def test_registar_atribui_ids_sequenciais():
    a1 = services.registar("Rex", "Cão", "Labrador", 3)
    a2 = services.registar("Mia", "Gato", "Siamês", 2)
    assert (a1.id, a2.id) == (1, 2)


def test_registar_aceita_idade_em_texto():
    animal = services.registar("Rex", "Cão", "Labrador", "4")
    assert animal.idade == 4


def test_registar_nome_vazio():
    with pytest.raises(ValueError):
        services.registar("   ", "Cão", "Labrador", 3)


def test_registar_idade_nao_numerica():
    with pytest.raises(ValueError):
        services.registar("Rex", "Cão", "Labrador", "abc")


def test_registar_idade_negativa():
    with pytest.raises(ValueError):
        services.registar("Rex", "Cão", "Labrador", -1)


def test_listar_vazio():
    assert services.listar() == []


def test_listar_devolve_animais_registados():
    services.registar("Rex", "Cão", "Labrador", 3)
    services.registar("Mia", "Gato", "Siamês", 2)
    nomes = [a["nome"] for a in services.listar()]
    assert nomes == ["Rex", "Mia"]