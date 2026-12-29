# Listas e tuplas armazenam vários elementos de forma ordenada
# Listas são mutáveis e tuplas são imutáveis

cores_list = ['amarelo', 'verde', 'azul', 'vermelho']
cores_tuple = ('amarelo', 'verde', 'azul', 'vermelho')

# type() - Identifica o tipo de dado de uma variável
print(type(cores_list))
print(type(cores_tuple))

print()

# Multiplicando uma tupla para repetir seus elementos
# Essa operação cria uma nova tupla
duas_tuplas = cores_tuple * 2
print(duas_tuplas)

print()

# append() - Adiciona um novo elemento ao final da lista
cores_list.append('roxo')
print(cores_list)

# Tuplas são imutáveis e não possuem o método append()
# A linha abaixo provocaria um erro (AttributeError)
# cores_tuple.append('roxo')

# Exibindo a tupla original, que permanece inalterada
print(cores_tuple)