"""Funções de apresentação de dados na consola."""
def mostrar_tabela(animais: list[dict]) -> None:
    """Mostra os animais em formato de tabela."""
    if not animais:
        print("Não há animais registados.")
        return

    cabecalho = ("ID", "Nome", "Espécie", "Raça", "Idade", "Saúde")
    linhas = [
        (str(a["id"]), a["nome"], a["especie"], a["raca"],
         str(a["idade"]), a["estado_saude"])
        for a in animais
    ]
    larguras = [max(len(c) for c in coluna)
                for coluna in zip(cabecalho, *linhas)]

    def formatar(linha):
        return " | ".join(c.ljust(w) for c, w in zip(linha, larguras))

    print(formatar(cabecalho))
    print("-+-".join("-" * w for w in larguras))
    for linha in linhas:
        print(formatar(linha))