nome = "Cássio Nunes" #string
idade = 33 #integer
altura = 1.75 #float
mensagem = "Boa noite!" #string
programador = True #boolean

print(nome)
print(idade)
print(altura)
print(type(mensagem))
print(type(idade))
print(type(altura))
print(type(programador))

#aprendendo concatenação de strings

nome = "Cássio Nunes"
idade = 33
print(f"Meu nome é {nome} e tenho {idade} anos de idade.")

#aprendendo a receber entradas do usuário
nome = input("Qual é o seu nome? ")
idade = int(input("Qual é a sua idade? "))
print(f"Olá, {nome}! Você tem {idade} anos de idade.")