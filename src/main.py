import services


def menu():
    while True:
        print("\n=== LAR DE ANIMAIS ===")
        print("1. Registar animal\n2. Listar animais")
        print("3. Atualizar animal\n4. Apagar animal\n0. Sair")
        op = input("Opção: ").strip()
        if op == "1":
            a = services.registar(input("Nome: "), input("Espécie: "),
                                  input("Raça: "), int(input("Idade: ")))
            print(f"Registado com id {a.id}.")
        elif op == "2":
            for a in services.listar():
                print(a)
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