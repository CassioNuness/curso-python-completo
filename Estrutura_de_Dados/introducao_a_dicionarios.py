# Dicionários (dict)
# Armazenam informações no formato de chave e valor
# Aceitam valores de diferentes tipos: string, int, float, bool

# Criando um dicionário com os dados de uma aluna
aluno = {
    'nome': 'Ana',
    'idade': 16,
    'nota_final': 'A',
    'aprovação': True
}

# Exibindo o dicionário completo
print(aluno)

# Acessando os valores pelas suas respectivas chaves
print(f'Nome: {aluno["nome"]}')
print(f'Idade: {aluno["idade"]}')
print(f'Nota final: {aluno["nota_final"]}')
print(f'Aprovação: {aluno["aprovação"]}')

# Adicionando uma nova chave e seu valor ao dicionário
aluno.update({'endereco': 'Rua A'})

# Buscando um valor pela chave, sem gerar erro caso não exista
print(aluno.get('endereco', 'Não existe'))

# Exibindo o dicionário atualizado
print(aluno)