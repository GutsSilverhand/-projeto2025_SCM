
produtos = []

def cadastrar_produto(nome, preco):
    produto = {
        "nome": nome,
        "preco": preco
    }

    produtos.append(produto)
    print("Produto cadastrado com sucesso!")

def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")

    for produto in produtos:
        print(f"Nome: {produto['nome']}")
        print(f"Preço: R$ {produto['preco']:.2f}")
        print("------------------------")
