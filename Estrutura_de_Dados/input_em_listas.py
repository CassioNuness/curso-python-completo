# Solicitando ao usuário os nomes das frutas
frutas_usuario = input('Digite o nome das frutas separados por vírgula: ')

# split() - Divide o texto utilizando a vírgula como separador
frutas_lista = frutas_usuario.split(',')

# Percorrendo a lista para remover espaços desnecessários
# strip() - Remove espaços no início e no final do texto
for i in range(len(frutas_lista)):
    frutas_lista[i] = frutas_lista[i].strip()

# Exibindo a lista completa
print(frutas_lista)