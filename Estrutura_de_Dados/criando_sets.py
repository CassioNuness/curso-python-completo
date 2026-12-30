# ==========================================
# SETS (CONJUNTOS)
# ==========================================

# Os sets são estruturas de dados semelhantes às listas.
# Não permitem elementos duplicados.
# Não possuem uma ordem garantida.
# Não permitem acessar elementos por índices.
# Não precisam de importação.

list1 = [10, 20, 30, 40, 50]
list2 = [10, 20, 60, 70]

# Convertendo as listas em sets
num1 = set(list1)
num2 = set(list2)

# ==========================================
# UNIÃO (UNION)
# ==========================================

# O operador | une os elementos dos dois sets,
# eliminando os valores duplicados.

print(num1 | num2)

# Resultado: {10, 20, 30, 40, 50, 60, 70}

# ==========================================
# DIFERENÇA (DIFFERENCE)
# ==========================================

# O operador - retorna os elementos que existem
# no primeiro set, mas não existem no segundo.

print(num1 - num2)

# Resultado: {30, 40, 50}

# ==========================================
# DIFERENÇA SIMÉTRICA (SYMMETRIC DIFFERENCE)
# ==========================================

# O operador ^ retorna os elementos exclusivos
# de cada set, excluindo os elementos em comum.

print(num1 ^ num2)

# Resultado: {30, 40, 50, 60, 70}

# ==========================================
# INTERSEÇÃO (INTERSECTION)
# ==========================================

# O operador & retorna somente os elementos
# que existem nos dois sets.

print(num1 & num2)

# Resultado: {10, 20}

# ==========================================
# QUANTIDADE DE ELEMENTOS
# ==========================================

# A função len() retorna a quantidade
# de elementos existentes no set.

print(len(num1))

# Resultado: 5

# Observação:
# A ordem dos elementos exibidos pode variar,
# pois os sets não possuem ordenação garantida.