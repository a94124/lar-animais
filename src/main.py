import services
import ui
"""Menu principal da aplicação de consola."""
def menu():
    """Mostra o menu principal e executa a opção escolhida até o utilizador sair."""
    while True:
        print("\n=== LAR DE ANIMAIS ===")
        print("1. Registar animal\n2. Listar animais")
        print("3. Atualizar animal\n4. Apagar animal\n0. Sair")
        op = input("Opção: ").strip()
        if op == "1":
            try:
                a = services.registar(
                    input("Nome: "), input("Espécie: "),
                    input("Raça: "), input("Idade: ")
                )
                print(f"Registado com id {a.id}.")
            except ValueError as erro:
                print(f"Erro: {erro}")
        elif op == "2":
            ui.mostrar_tabela(services.listar())
        elif op == "3":
            campos = {"1": "nome", "2": "especie", "3": "raca",
                      "4": "idade", "5": "estado_saude"}
            try:
                id_animal = int(input("Id do animal: "))
                print("1. Nome  2. Espécie  3. Raça  4. Idade  5. Estado de saúde")
                campo = campos.get(input("Campo a alterar: ").strip())
                if campo is None:
                    print("Opção inválida.")
                    continue
                ok = services.atualizar(id_animal, campo, input("Novo valor: "))
                print("Atualizado." if ok else "Animal não encontrado.")
            except ValueError as erro:
                print(f"Erro: {erro}")
        elif op == "4":
            try:
                id_animal = int(input("Id do animal a apagar: "))
            except ValueError:
                print("Erro: o id tem de ser um número.")
                continue
            if input("Tem a certeza? (s/n): ").strip().lower() == "s":
                ok = services.apagar(id_animal)
                print("Apagado." if ok else "Animal não encontrado.")
            else:
                print("Operação cancelada.")
        elif op == "0":
            break


if __name__ == "__main__":
    menu()