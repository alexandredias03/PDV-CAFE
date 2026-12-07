import sys

NOME_CAFETERIA = "Café conseguimos"
TAXA_ENTREGA: float  = 0.50 
VALOR_MIN_FRETE_GRATIS: float = 50 # valor minimo para frete
DESCONTO_VIP: float = 0.3
e_vip = False

PRODUTOS = ["Pão","Misto Quente", "Pão na chapa","Café", "Pão de queijo"]
PRECOS: list[float] = [0.80, 1.0, 1.30, 1.0, 0.50]
qtd_estoque: list[int] = [20, 2, 3, 100, 30] #unds de medida kg, un por conta disso float
carrinho = []
'''
print(NOME_CAFETERIA) # String texto
print(TAXA_ENTREGA) # Constante valor fixo 
print(VALOR_MIN_FRETE_GRATIS) # Constante valor fixo
print(DESCONTO_VIP) # Float
print("Produtos: ",PRODUTOS[4]) # Array lista de produtos P�o de queijo
print("Preços:",PRECOS[4]) # Array lista de precos  0.5
print(qtd_estoque[4]) #  Array lista estoques 30 em minha visao correto pao de quiejo 50 cents 30 em estoque
print(carrinho) 
print(e_vip) # Bool diz se aquele cliente é VIp
'''

produto_vendido = 3 # futuramente adicionar um input
qtd_desejada = 50 # futuramente adicionar um input


print(PRODUTOS[produto_vendido]) # busca o produto no array que e selecionado na variavel
print(f"Quantidade da venda: {qtd_desejada}") # imprimi o valor da variavel
tem_estoque = qtd_desejada <= qtd_estoque[produto_vendido] # cria a variavel nova e faz um calculo do estoque, qtd de produto vendida é menor ou igual qtd do estoque do produto 
# print(tem_estoque) # bool
# print("Preço:", PRECOS[produto_vendido]) # busca no array preço e encontra pela variavel setada 
# print("Em estoque:", qtd_estoque[produto_vendido]) # busca no array estoque e encontra pela variavel setada 


if tem_estoque:
    qtd_estoque[produto_vendido] -= qtd_desejada # pega a qtd do estoque do produto subtrair pela quantidade vendida / -= subtrair a variavel e atualiza a propria com a subtração 
    subtotal = qtd_desejada * PRECOS[produto_vendido]
    if e_vip == True:
        desconto = subtotal * DESCONTO_VIP
        subtotal = subtotal - desconto   # 2,4
    else:
        desconto = 0
    print(f"Estoque atual: {qtd_estoque[produto_vendido]}\nPedido: {subtotal:.2f} R$\nProduto com estoque, adicionado ao carrinho!\nDesconto de {desconto:.2f} " )
    carrinho.append((produto_vendido, subtotal))
    print(carrinho)
else:
    print(f"Estoque insuficiente: ",qtd_estoque[produto_vendido])
    sys.exit()


entrega = input("Pra viagem? \n1 - SIM || 2 - NÃO: ")

# VIP não cobra frete!! 
frete = subtotal <= VALOR_MIN_FRETE_GRATIS
if entrega == "1":  
    if frete == True and e_vip == False:
        distancia = float(input("Qual a distancia: "))
        custo_frete = distancia * TAXA_ENTREGA
        subtotal = custo_frete + subtotal
        print(f"Pedido + Frete a pagar: {subtotal:.2f} R$")
    else:
        print(f"Pedido a pagar: {subtotal:.2f}\nFrete é gratis, Obrigado volte sempre!")
elif entrega == "2":
    print(f"Pedido a pagar {subtotal:.2f}\nObrigado.")
else:
    print("Erro!")



