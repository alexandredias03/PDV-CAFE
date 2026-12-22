import sys

NOME_CAFETERIA = "Café conseguimos"
TAXA_ENTREGA: float  = 0.50 
VALOR_MIN_FRETE_GRATIS: float = 50 # valor minimo para frete
DESCONTO_VIP: float = 0.3
e_vip = False
FORMAS_PAGAMENTOS = ["PIX","Crédito","Débito","Dinheiro"] 

PRODUTOS = ["Pão","Misto Quente", "Pão na chapa","Café", "Pão de queijo"]
PRECOS: list[float] = [0.80, 1.0, 1.30, 1.0, 0.50]
qtd_estoque: list[int] = [20, 2, 3, 100, 30] #unds de medida kg, un por conta disso float
carrinho = []
total_carrinho = 0 

continuar = "1"

while continuar == "1":

    produto = int(input("Digite o id do produto: "))
    if 0 <= produto < len(PRODUTOS):
        quantidade = int(input("Quantidade: "))
        valor = PRECOS[produto]
        carrinho.append((produto, quantidade, valor))

    else: 
        print("ID inválido! Escolha um produto válido.")

    if quantidade <= 0 or quantidade > qtd_estoque[produto]: # Parei aqui continuar codigo...
        print("Não há saldo desse produto.")

    while True: 
    
        continuar = input("Adicionar mais itens? 1 - SIM || 2 - NÃO: ")
        if continuar == "1" or continuar == "2":
            break
        print("Responda 1 ou 2")
    
    quer_pedir = continuar



for produto, quantidade, valor in carrinho:
    total_produto = round(quantidade * valor, 2)
    total_carrinho += total_produto
    print(f"{PRODUTOS[produto]} x{quantidade}: {total_produto:.2f}")

while True: 
    respostavip = input("Cliente VIP? \n1 - SIM || 2 - NÃO: ")

    if respostavip == "1":
        e_vip = True
        break
    elif respostavip == "2":
        e_vip = False
        break
    else:
        print("Opção inválida!")


if e_vip == True:
    desconto = total_carrinho * DESCONTO_VIP
    total_carrinho =   total_carrinho - desconto
    print(f"Desconto de {desconto:.2f} R$")

total_carrinho = round(total_carrinho, 2)
print(f"Total: {total_carrinho:.2f}")

while True:
    entrega = input("Pra viagem? \n1 - SIM || 2 - NÃO: ")

    # VIP não cobra frete!! 
    frete = total_carrinho <= VALOR_MIN_FRETE_GRATIS
    if entrega == "1":  
        if frete == True and e_vip == False:
            distancia = float(input("Qual a distancia(KM): "))
            custo_frete = distancia * TAXA_ENTREGA
            total_carrinho = custo_frete + total_carrinho
            print(f"Pedido + Frete a pagar: {total_carrinho:.2f} R$")
        else:
            print(f"Pedido a pagar: {total_carrinho:.2f}\nFrete é gratis, Obrigado volte sempre!")
        break
    elif entrega == "2":
        print(f"Pedido a pagar {total_carrinho:.2f}\nObrigado.")
        break
    else:
        print("Opção inválida! Digite 1 para SIM ou 2 para NÃO.")


while True:
    metod_pagamento = input("Qual seria a forma de pagamento:\n0 - PIX || 1 - Crédito || 2 - Débito || 3 - Dinheiro: ")
    
    pagamento = round(total_carrinho, 2) #função round arredonda os numeros
    
    if metod_pagamento == "0":
        print("Metodo de pagamento PIX.\nE-mail: cafepag@cafconseguimos.com.br || Telefone: +5511988887777")
        break
    elif metod_pagamento == "1":
        print("Insira dados do cartão: ")
        break
    elif metod_pagamento == "2":
        print("Insira dados do cartão: ")
        break
    elif metod_pagamento == "3":
        print(f"Dinheiro a receber: {pagamento:.2f} R$")
        a_pagar = float(input("Receber: "))
        if a_pagar == pagamento:
            print("Pagamento feito com sucesso!")
        elif a_pagar > pagamento:
            troco =  a_pagar - pagamento
            print(f"Troco: {troco:.2f} R$")
        elif a_pagar < pagamento:
            diferenca = pagamento - a_pagar
            print(f"Falta realizar um pagamento ainda de: {diferenca:.2f} R$")
        break
    else:
        print("Opção inválida!")
    



