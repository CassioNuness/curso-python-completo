# Função Map
# Aplica uma função a cada elemento de um iterável
# Pode ser utilizada com listas, tuplas, entre outros

# Criando uma lista de números
lista1 = [1, 2, 3, 4]

# Criando uma função que multiplica um número por 2
def multi(x):
    return x * 2

# Aplicando a função multi a cada elemento da lista
lista2 = map(multi, lista1)

# Exibindo a lista original
print(f'Lista original: {lista1}')

# Convertendo o resultado do map em uma lista
print(f'Lista multiplicada: {list(lista2)}')