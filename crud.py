from pizza import Pizza
import storage

def cadastrar():
    pedidos = storage.carregar()

    print("\n--- Novo Pedido de Pizza ---")
    
    # Sabores (podem ser vários separados por vírgula)
    sabores_str = input("Sabores (separe por vírgula se for meio a meio): ")
    sabores = [s.strip() for s in sabores_str.split(",")]
    
    tamanho = input("Tamanho (P/M/G/GG): ").upper()
    massa = input("Tipo de Massa (Tradicional/Fina/Pan): ")

    novo_id = 1 if not pedidos else pedidos[-1].id + 1

    nova_pizza = Pizza(novo_id, sabores, tamanho, massa)
    pedidos.append(nova_pizza)

    storage.salvar(pedidos)
    print("\n✅ Pizza adicionada ao pedido!\n")

def consultar():
    pedidos = storage.carregar()

    if not pedidos:
        print("\n📭 Nenhum pedido pendente.\n")
        return
    
    print("\n" + "="*70)
    print(f"{'ID':<4} | {'Tamanho':<8} | {'Massa':<12} | {'Sabores'}")
    print("-" * 70)

    for p in pedidos:
        sabores_formatados = ", ".join(p.sabores)
        print(f"{p.id:<4} | {p.tamanho:<8} | {p.massa:<12} | {sabores_formatados}") 
    
    print("="*70 + "\n")

def cancelar_pedido():
    pedidos = storage.carregar()

    if not pedidos:
        print("Nenhum pedido para cancelar.\n")
        return
    
    consultar()
    
    try:
        id_excluir = int(input("Digite o ID do pedido que deseja cancelar/entregar: "))
    except ValueError:
        print("ID Inválido.\n")
        return
    
    novos = [p for p in pedidos if p.id != id_excluir]

    if len(novos) == len(pedidos):
        print("Pedido não encontrado.\n")
    else:
        storage.salvar(novos)
        print("--- Pedido removido com sucesso! ---\n")