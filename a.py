PRODUTOS = ["Pão","Misto Quente", "Pão na chapa","Café", "Pão de queijo"]
PRECOS: list[float] = [0.80, 1.0, 1.30, 1.0, 0.50]
total_carrinho = 0 
carrinho = []
continuar = "1"



while continuar == "1":
    produto = int(input("Digite o id do produto: "))
    quantidade = int(input("Quantidade: "))
    carrinho.append((produto, quantidade))
    continuar = input("Adicionar mais itens? 1 - SIM || 2 - NÃO: ")

print(carrinho)