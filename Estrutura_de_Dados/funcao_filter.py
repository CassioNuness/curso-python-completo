# Função Filter
# Filtra os elementos de um iterável com base em uma condição
# Mantém somente os elementos que atendem à condição

# Criando uma lista de valores
valores = [10, 12, 34, 44, 57]

# Exibindo a lista original
print(f'Lista original: {valores}')

# Criando uma função que verifica se o valor é maior que 20
def remover20(x):
    return x > 20

# Utilizando Map para verificar a condição de cada elemento
print(f'Resultado com Map: {list(map(remover20, valores))}')

# Utilizando Filter para manter somente os valores maiores que 20
print(f'Resultado com Filter: {list(filter(remover20, valores))}')

# Utilizando Filter com Lambda
print(f'Resultado com Filter e Lambda: {list(filter(lambda x: x > 20, valores))}')