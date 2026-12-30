# Criando um set de números
s1 = {1, 2, 3, 4, 5, 6}

# Adicionando vários elementos sem permitir duplicatas
s1.update([6, 7, 8, 9, 10])

# Removendo um elemento existente
s1.remove(3)

# Remove um elemento caso exista, sem gerar erro
s1.discard(90)

# Exibindo o set atualizado
print(s1)