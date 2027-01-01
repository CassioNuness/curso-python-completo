# Tratamento de erros (Try e Except com input)
# Evita que uma entrada inválida interrompa o programa
# Permite exibir mensagens de erro personalizadas

try:
    # Solicitando um valor inteiro ao usuário
    valor = int(input('Digite o valor do seu produto: '))

    # Exibindo o valor informado
    print(f'Valor do produto: R$ {valor:.2f}')

except ValueError:
    # Exibindo uma mensagem caso o valor seja inválido
    print('Erro: favor digitar um número inteiro!')


# Demonstrando que o programa continua após o erro
print('O programa continua executando normalmente.')