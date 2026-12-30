from sys import getsizeof

# Generator Expressions
# Geram os valores conforme são necessários
# Geralmente utilizam menos memória que listas
# O getsizeof() retorna o tamanho do objeto em bytes

# ==========================================
# List Comprehension
# ==========================================

# Criando uma lista de números multiplicados por 10
numeros = [x * 10 for x in range(100)]

# Exibindo o tipo, os valores e o tamanho do objeto
print(f'Tipo: {type(numeros)}')
print(f'Valores da lista: {numeros}')
print(f'Memória utilizada: {getsizeof(numeros)} bytes')

print('=' * 50)

# ==========================================
# Generator Expressions
# ==========================================

# Criando um gerador de números multiplicados por 10
numeros = (x * 10 for x in range(100))

# Exibindo o tipo e o tamanho do gerador
print(f'Tipo: {type(numeros)}')
print(f'Memória utilizada: {getsizeof(numeros)} bytes')

# Convertendo o gerador em uma lista para exibir os valores
print(f'Valores do gerador: {list(numeros)}')