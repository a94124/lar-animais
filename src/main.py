import services
import ui

def menu():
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
            ok = services.atualizar(int(input("Id: ")),
                                    estado_saude=input("Novo estado de saúde: "))
            print("Atualizado." if ok else "Animal não encontrado.")
        elif op == "4":
            ok = services.apagar(int(input("Id: ")))
            print("Apagado." if ok else "Animal não encontrado.")
        elif op == "0":
            break


if __name__ == "__main__":
    menu()