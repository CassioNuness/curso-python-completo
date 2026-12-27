# While Loop (Laço de Repetição)
# Executa o bloco de código enquanto a condição for verdadeira.

valor = 100
dia = 0

# Repete enquanto o valor do produto for maior ou igual a 20.
while valor >= 20:
    # Incrementa a quantidade de dias.
    dia += 1

    print(f'No dia {dia} o produto vai ser vendido por R${valor}')

    # Reduz o valor do produto em R$ 5 a cada iteração.
    valor -= 5