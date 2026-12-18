PRODUTOS = ["Pão","Misto Quente", "Pão na chapa","Café", "Pão de queijo"]
PRECOS: list[float] = [0.80, 1.0, 1.30, 1.0, 0.50]

total_carrinho = 0 
carrinho = []
continuar = "1"

while continuar == "1":
    produto = int(input("Digite o id do produto: "))
    if 0 <= produto < len(PRODUTOS):
        quantidade = int(input("Quantidade: "))
        valor = PRECOS[produto]
        carrinho.append((produto, quantidade, valor))
    else: 
        print("ID inválido! Escolha um produto válido.")

    continuar = input("Adicionar mais itens? 1 - SIM || 2 - NÃO: ")


for produto, quantidade, valor in carrinho:
    total_produto = round(quantidade * valor, 2)
    total_carrinho += total_produto
    print(f"{PRODUTOS[produto]} x{quantidade}: {total_produto:.2f}")

total_carrinho = round(total_carrinho, 2)
print(f"Total: {total_carrinho:.2f}")
