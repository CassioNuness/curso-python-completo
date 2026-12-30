# List Comprehension
# Permite criar uma nova lista a partir de uma existente
# Utiliza uma sintaxe mais compacta

# Criando uma lista de frutas
frutas1 = ['abacate', 'banana', 'morango', 'kiwi', 'abacaxi']

# Exibindo a lista original
print(f'Lista original: {frutas1}')

# ==========================================
# Modo tradicional
# ==========================================

# Criando uma lista vazia
frutas2 = []

# Percorrendo a lista e verificando se a fruta contém a letra b
for item in frutas1:
    if 'b' in item:
        frutas2.append(item)

# Exibindo o resultado
print(f'Modo tradicional: {frutas2}')

# ==========================================
# List Comprehension
# ==========================================

# Criando uma lista com as frutas que contêm a letra b
frutas3 = [item for item in frutas1 if 'b' in item]

# Exibindo o resultado
print(f'List Comprehension: {frutas3}')