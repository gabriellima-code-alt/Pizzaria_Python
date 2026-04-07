import crud

def menu():
    while True:
        print("🍕 PIZZARIA PYTHON 🍕")
        print("1 - Novo Pedido")
        print("2 - Listar Pedidos")
        print("3 - Finalizar/Cancelar Pedido")
        print("4 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            crud.cadastrar()
        elif op == "2":
            crud.consultar()
        elif op == "3":
            crud.cancelar_pedido()
        elif op == "4":
            print("Encerrando sistema... Até logo!")
            break
        else:
            print("Opção Inválida!\n")

if __name__ == "__main__":
    menu()