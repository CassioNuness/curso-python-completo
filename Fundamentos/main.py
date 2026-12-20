from modularizacao import saudacao, soma, verificar_idade

saudacao("Alice")
resultado = soma(5, 3)
print(f'Resultado da soma: {resultado}')

minha_idade = int(input("Digite sua idade: "))
if verificar_idade(minha_idade):
    print(f'{minha_idade} anos é maior ou igual a 18.')
else:
    print(f'{minha_idade} anos não é maior ou igual a 18.')