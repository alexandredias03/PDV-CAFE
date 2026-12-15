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


for produto, quantidade in carrinho:
    print(f"{PRODUTOS[produto]}: {quantidade}")


for indice, valor in carrinho:
    total_carrinho += valor
    total_carrinho = round(quantidade * PRECOS[produto], 2)
    total_carrinho = round(total_carrinho, 2)
print(f"Total: {total_carrinho:.2f}")
print(indice, valor, quantidade, produto, total_carrinho)
#0, 3, 1, 3, 2, 2,
