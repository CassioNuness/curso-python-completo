# Criando uma lista de frutas
frutas = ['Maçã', 'Banana', 'Uva', 'Laranja']

# Exibindo a lista completa
print(f'Lista original: {frutas}')

# Acessando elementos pelo índice (começa em 0)
print(f'Primeira fruta: {frutas[0]}')
print(f'Segunda fruta: {frutas[1]}')

# Acessando o último elemento da lista
print(f'Última fruta: {frutas[-1]}')

# Alterando um elemento da lista
frutas[1] = 'Morango'
print(f'Lista alterada: {frutas}')

# Adicionando um elemento ao final da lista
frutas.append('Abacaxi')
print(f'Lista atualizada: {frutas}')

# Inserindo um elemento em uma posição específica
frutas.insert(1, 'Manga')
print(f'Lista após inserção: {frutas}')

# Removendo um elemento pelo seu valor
frutas.remove('Uva')
print(f'Lista após remoção: {frutas}')

# Removendo o último elemento da lista
fruta_removida = frutas.pop()
print(f'Fruta removida: {fruta_removida}')

# Exibindo a quantidade de elementos
print(f'Quantidade de frutas: {len(frutas)}')

# Exibindo a lista final
print(f'Lista final: {frutas}')