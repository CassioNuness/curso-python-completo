# Dicionários (dict)
# Armazenam informações no formato de chave e valor
# Aceitam valores de diferentes tipos, inclusive listas

# Criando um dicionário com os dados de uma aluna
aluno = {
    'nome': 'Ana',
    'idade': 16,
    'nota_final': 'A',
    'aprovação': True,
    'Materias': ['Fisica', 'Matematica', 'Ingles']
}

# Percorrendo as chaves e os valores do dicionário
for keys, values in aluno.items():
    print(f'{keys}: {values}')

# Exibindo o dicionário completo
print(f'\nDicionário completo: {aluno}')

# Acessando a lista de matérias
print(f'Matérias: {aluno.get("Materias")}')

# Exibindo a quantidade de itens do dicionário
print(f'Quantidade de itens: {len(aluno)}')

# Exibindo os pares de chaves e valores
print(f'\nItens: {aluno.items()}')

# Exibindo somente as chaves
print(f'Chaves: {aluno.keys()}')

# Exibindo somente os valores
print(f'Valores: {aluno.values()}')