# Exemplo 1 - Agregando duas listas com zip()

cores = ['amarelo', 'verde', 'azul', 'vermelho']
valores = [10, 20, 30, 40]

# zip() combina os elementos das listas pela mesma posição
duas_listas = zip(cores, valores)

# Convertendo o objeto zip em uma lista de tuplas
print(list(duas_listas))

# Separando os exemplos no terminal
print()

# Exemplo 2 - Aplicação prática com produtos e preços

produtos = ['Notebook', 'Mouse', 'Teclado']
precos = [3500, 80, 150]

# Percorrendo duas listas simultaneamente com for e zip()
for produto, preco in zip(produtos, precos):
    # Exibindo o produto e seu preço com duas casas decimais
    print(f'O {produto} custa R$ {preco:.2f}.')