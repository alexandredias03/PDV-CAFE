# PDV Café - Planejamento e progresso

**Última atualização:** 21/12/2026

## Como marcar o progresso

- Terminou um item? Troque `[ ]` por `[x]` e, se quiser, escreva a data no fim da linha.
- Item começado, mas não terminado: deixe `[ ]` e acrescente "(em andamento)".
- Ao fim de cada sessão de estudo, atualize **três coisas**: a data acima, a seção "Onde estou agora" e a seção "Dores anotadas".
- Se usar Git, faça um commit a cada atualização (por exemplo: `git commit -m "Passo 4: estoque por item"`).
- No começo de uma conversa nova, cole este arquivo junto com o código atual (veja o prompt no final).

---

## Onde estou agora

- **Passo atual:** Passo 4, Parte C (carrinho com vários itens no programa principal).
- **Arquivo principal:** `pdv_v2.py`.
- **O que já funciona:** carrinho com vários itens (`while` e `for`), validação do id do produto, desconto VIP sobre o total, entrega e frete, formas de pagamento (PIX, crédito, débito e dinheiro com troco) e laços de validação nas perguntas.
- **Próxima tarefa:** conferir o estoque de cada item ao adicioná-lo ao carrinho (quantidade maior que zero e no máximo igual ao estoque).

### Arquivos do projeto

| Arquivo | Para que serve |
|---|---|
| `rascunho.py` | versão dos Passos 1 a 3 (vende um produto por execução) |
| `pdv_v2.py` | versão atual, com carrinho de vários itens |
| `teste_carrinho.py` | experimento do `for` e da soma do total |
| `teste_while.py`, `teste_while2.py` | experimentos do `while` |
| `README.md` | apresentação do projeto para o GitHub |
| `treino_for.pdf` | exercícios extras para treinar o `for` |

---

## Roteiro

### Passo 1: constantes e listas - concluído

- [x] Constantes com a convenção PEP 8
- [x] Listas de produtos, preços, estoque e carrinho
- [ ] Pendência pequena: `VALOR_MIN_FRETE_GRATIS` está como `50` (int) com anotação `float`
- [ ] Pendência pequena: comentário do `qtd_estoque` fala em kg e float, mas a lista é de `int`
- [ ] Pendência pequena: "Produtos:" virar "Produto:" e corrigir o caractere quebrado no comentário

### Passo 2: primeira venda - concluído

- [x] Variáveis do pedido e comparação que gera um `bool` (`<=`)
- [x] `if/else` com `-=` no estoque e `.append` no carrinho
- [x] Subtotal formatado com `:.2f`
- [x] Testes: Pão × 2, Misto Quente × 5 e Café × 1

### Passo 3: regras de negócio - concluído

- [x] Desconto VIP
- [x] Entrega e frete (`if/elif/else`, `and`)
- [x] Formas de pagamento e dinheiro com troco
- [x] Arredondar com `round` onde o dinheiro nasce

### Passo 4: carrinho com vários itens - em andamento

- [x] Parte A: `for` percorrendo o carrinho e somando o total
- [x] Parte B: `while` para continuar comprando
- [x] Parte C1: levar o carrinho para o `pdv_v2.py`
- [x] Validar o id do produto (`0 <= produto < len(PRODUTOS)`)
- [x] Laços de validação: VIP, entrega, forma de pagamento e "continuar"
- [x] Desconto VIP sobre o total do carrinho
- [ ] **C2:** conferir o estoque ao adicionar o item (quantidade > 0 e <= estoque)
- [ ] **C2:** diminuir o estoque (atenção: o mesmo produto adicionado duas vezes)
- [ ] Carrinho vazio: não seguir para a entrega e o pagamento
- [ ] Dinheiro insuficiente: pedir o restante até completar o valor
- [ ] Limpeza: apagar a linha `quer_pedir = continuar`, que não é usada
- [ ] **C3:** testes finais (estoque, VIP, frete e pagamentos)

### Passo 5: funções

- [ ] Uma função para perguntar uma opção válida (os laços de validação se repetem)
- [ ] `calcular_desconto`, `calcular_frete` e `receber_pagamento`
- [ ] `return` no lugar de `sys.exit()`
- [ ] Juntar Crédito e Débito (`or`)

### Passo 6: dicionários e tratamento de erros

- [ ] Produto como dicionário (nome, preço e estoque juntos), no lugar das listas paralelas
- [ ] `try/except` para letras em `int(input(...))` e `float(input(...))`

### Passo 7: arquivos e pastas

- [ ] Dividir o código em módulos (dados, regras e programa principal)

### Passo 8: dados que não somem

- [ ] Salvar o estoque em arquivo
- [ ] Banco de dados (SQLite) com produtos e vendas

### Passo 9: menus e login

- [ ] Menu principal do caixa
- [ ] Cardápio mostrando só produtos com estoque
- [ ] Cadastro de clientes e regra para ser VIP
- [ ] Cartão simulando a maquininha (aprovado ou recusado)
- [ ] Login

---

## Regras de negócio decididas

- A venda é permitida quando a quantidade pedida é **menor ou igual** ao estoque.
- O desconto VIP é de **30%** sobre o total do carrinho, antes do frete.
- O frete é a distância em km × **R$ 0,50**.
- Frete grátis para total **acima** de R$ 50,00 (exatamente R$ 50,00 paga frete).
- Cliente **VIP nunca paga frete**.
- Formas de pagamento: PIX, crédito, débito e dinheiro (com troco).
- O carrinho guarda `(id do produto, quantidade, preço unitário)`.
- Dinheiro: arredondar com `round(valor, 2)` onde ele nasce e mostrar com `:.2f`.

---

## Dores anotadas

- Quantidade 0 ou negativa ainda é aceita.
- Carrinho vazio segue para o pagamento com total 0.00.
- Letra no lugar de número em `int(input(...))` e `float(input(...))` quebra o programa.
- No dinheiro insuficiente, o programa mostra quanto falta e termina.
- Crédito e débito repetem o mesmo código e não simulam a maquininha.
- O estoque volta ao inicial a cada execução.
- Os laços de validação são parecidos entre si (pedem função).
- Nome, preço e estoque ficam em listas paralelas (pedem dicionário).
- Tudo está em um arquivo só.
- Quem é VIP hoje é perguntado ao caixa (falta um cadastro de clientes).

---

## Prompt para continuar em outra conversa

Abra um chat novo, cole o texto abaixo e depois cole **o conteúdo deste arquivo** e **o código atual do `pdv_v2.py`**.

```text
Aja como meu mentor de programação. Responda sempre em português do Brasil.

Estou aprendendo lógica de programação e Python com um projeto prático: um sistema de caixa e controle de estoque (PDV) de uma cafeteria, no terminal. Estamos construindo "de dentro para fora". Abaixo estão o meu planejamento (com o progresso marcado) e o meu código atual. Continue de onde eu parei, na "Próxima tarefa".

Como você deve me ensinar:
- Uma tarefa pequena de cada vez. NÃO me entregue o código pronto: eu quero escrever a solução.
- Cada passo tem uma missão, pontos para eu decidir e o pedido para eu colar o código e explicar minhas decisões com minhas palavras.
- Quando eu errar, faça perguntas que me levem a descobrir o erro. Se eu disser que não sei, dê uma dica ou a resposta de uma convenção, explicando o raciocínio.
- Mostre sintaxe nova com exemplos de OUTRO contexto (uma locadora de bicicletas, uma pizzaria), sem resolver o meu problema.
- Revise meu código ponto a ponto: o que está certo e o que ajustar.
- Se eu ficar perdido, divida em pedaços menores e explique com um exemplo concreto e completo.
- Quando eu pedir reforço de um conceito, dê exemplos e exercícios curtos.
- Não insista em detalhes de estilo que não causam erro, mas avise sempre quando algo estiver errado ou puder causar problema depois.
- Quando uma limitação aparecer, peça para eu anotá-la como "dor" para resolvermos depois.
- Ao fim de cada etapa concluída, me lembre de marcar o PLANEJAMENTO.md.

Comece me lembrando a missão da próxima tarefa em poucas linhas e espere eu mandar meu código.

=== MEU PLANEJAMENTO (PLANEJAMENTO.md) ===
[cole aqui o conteúdo do PLANEJAMENTO.md]

=== MEU CÓDIGO ATUAL (pdv_v2.py) ===
[cole aqui o código]
```
