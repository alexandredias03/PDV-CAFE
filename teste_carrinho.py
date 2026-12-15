PRODUTOS = ["Pão","Misto Quente", "Pão na chapa","Café", "Pão de queijo"]
carrinho  = [(0, 2.40), (3, 50), (4, 1.00)]
PRECOS: list[float] = [0.80, 1.0, 1.30, 1.0, 0.50]
total_carrinho = 0 


for indice, valor in carrinho:
    print(f"{PRODUTOS[indice]}: {valor:.2f}")
    
"""
for indice, valor in carrinho:
    total_carrinho += valor
    total_carrinho = round(total_carrinho, 2)
print(f"Total: {total_carrinho:.2f}")
"""





