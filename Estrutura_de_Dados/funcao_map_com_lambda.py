# Função Map com Lambda
# Aplica uma função a cada elemento de um iterável
# A Lambda permite realizar operações sem criar uma função com def

# Criando uma lista de números
lista1 = [1, 2, 3, 4]

# Exibindo a lista original
print(f'Lista original: {lista1}')

# Aplicando Map com Lambda e armazenando o resultado
lista2 = map(lambda x: x * 2, lista1)

# Convertendo o resultado em uma lista
print(f'Lista multiplicada: {list(lista2)}')

# Aplicando Map com Lambda diretamente no print
print(f'Resultado direto: {list(map(lambda x: x * 2, lista1))}')