# Criando uma lista com diferentes tipos de dados
produtos = ['arroz', 'feijão', 'laranja', 'banana', 5, 6, 7, 8]

# Desempacotando os elementos da lista
# item1 recebe o primeiro elemento
# item2 recebe o segundo elemento
# *outros recebe os elementos intermediários em uma lista
# item8 recebe o último elemento
item1, item2, *outros, item8 = produtos

# Exibindo os valores extraídos
print(item1)
print(item2)
print(item8)
print(outros)