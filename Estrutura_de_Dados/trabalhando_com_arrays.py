# Importa o módulo array da biblioteca padrão do Python
from array import array

# ==========================================
# LISTAS (LIST)
# ==========================================

# As listas não precisam de importação.
# Permitem armazenar diferentes tipos de dados.
# São semelhantes aos arrays tradicionais do JavaScript e PHP.

letras = ['a', 'b', 'c', 'd']
numeros_i = [10, 20, 30, 40]
numeros_f = [1.2, 2.2, 3.2]

print('Exemplos de listas:')
print(letras)
print(numeros_i)
print(numeros_f)

# Uma lista também permite misturar tipos de dados
dados = ['Cássio', 33, 1.75, True]
print(dados)

print()

# ==========================================
# ARRAYS (ARRAY)
# ==========================================

# Os arrays precisam da importação do módulo array.
# Armazenam elementos de um mesmo tipo.
# Geralmente consomem menos memória para dados numéricos.

# Tipos de dados utilizados nos arrays:
# 'i' = números inteiros (int)
# 'f' = números decimais de precisão simples (float)
# 'd' = números decimais de precisão dupla (double)
# 'u' = caracteres Unicode (tipo descontinuado)

letras = array('u', ['a', 'b', 'c', 'd'])
numeros_i = array('i', [10, 20, 30, 40])
numeros_f = array('f', [1.2, 2.2, 3.2])

print('Exemplos de arrays:')
print(letras)
print(numeros_i)
print(numeros_f)

print()

# ==========================================
# MANIPULANDO ARRAYS
# ==========================================

# Adicionando um número inteiro ao array
numeros_i.append(50)
print(numeros_i)

# Removendo um elemento do array
numeros_i.remove(20)
print(numeros_i)

# Acessando um elemento pelo índice
print(numeros_i[0])

# Convertendo um array em uma lista
print(list(numeros_i))

# ==========================================
# EXEMPLO DE ERRO
# ==========================================

# Um array de inteiros não aceita strings.
# A linha abaixo causaria um TypeError.

# numeros_i.append('Python')

# ==========================================
# PRINCIPAIS DIFERENÇAS
# ==========================================

# LIST:
# - Aceita diferentes tipos de dados.
# - Não precisa de importação.
# - Possui maior flexibilidade.
# - Muito utilizada no desenvolvimento de sistemas.

# ARRAY:
# - Exige um tipo específico de dado.
# - Precisa de importação.
# - Armazenamento numérico mais compacto.
# - Útil para armazenar grandes quantidades de números.