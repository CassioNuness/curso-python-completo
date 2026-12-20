# Primeiro exemplo de lista

frutas = ['Abacate', 'Banana', 'Laranja', 'Maçã']

print(frutas)  # Exibir a lista completa
print(frutas[0])  # Exibir o primeiro elemento da lista

frutas.append('Uva')  # Adicionar um elemento ao final da lista
print(frutas)

frutas.remove('Banana')  # Remover um elemento da lista
print(frutas)

print(len(frutas))  # Exibir a quantidade de elementos da lista


# Segundo exemplo de lista

tarefas = []

tarefas.append('Estudar Python')
tarefas.append('Fazer exercícios')
tarefas.append('Ler documentação')

for tarefa in tarefas:
    print(tarefa)  # Exibir cada elemento da lista

# Tuplas são semelhantes às listas, mas são imutáveis. Uma vez criada, uma tupla não pode ser alterada.
meses = ('Janeiro', 'Fevereiro', 'Março', 'Abril')
print(meses)  # Exibir a tupla completa
# meses.append('Maio')  # Isso gerará um erro, pois tuplas não podem ser modificadas

# Dicionários são estruturas de dados que armazenam pares de chave-valor.
# Eles são úteis quando queremos associar informações a uma chave específica.

usuario = {
    'Nome': 'Cássio',
    'Idade': 33,
    'Cidade': 'Betim'
}
print(usuario)  # Exibir o dicionário completo
print(usuario['Nome'])  # Exibir o valor associado à chave 'Nome'
print(usuario['Idade'])  # Exibir o valor associado à chave 'Idade'
print(usuario['Cidade'])  # Exibir o valor associado à chave 'Cidade'

# Fazer um dicionario com input do usuario
aluno = {
    'Nome': input("Digite o nome do aluno: "),
    'Idade': int(input("Digite a idade do aluno: ")),
    'Cidade': input("Digite a cidade do aluno: ")
}
print(
    f'Aluno cadastrado: {aluno["Nome"]}, '
    f'Idade: {aluno["Idade"]}, '
    f'Cidade: {aluno["Cidade"]}'
)