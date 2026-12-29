# Listas permitem armazenar várias informações em uma variável
# e mantêm a sequência dos elementos.

numeros = [2, 3, 4, 5]
letras = ['a', 'b', 'c', 'd']

# Adicionando todos os elementos de letras à lista numeros
numeros.extend(letras)
print(numeros)

# Criando uma lista que contém outras listas (listas aninhadas)
itens = [['item1', 'item2'], ['item3', 'item4']]

# Acessando o segundo elemento da segunda lista
print(itens[1][1])