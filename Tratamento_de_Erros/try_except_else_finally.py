# Tratamento de erros (Try, Except, Else e Finally)
# Permite tratar erros e controlar a execução do programa

try:
    # Solicitando um valor inteiro ao usuário
    valor = int(input('Digite o valor do seu produto: '))

    # Exibindo o valor informado
    print(f'Valor do produto: R$ {valor:.2f}')

except ValueError:
    # Executado quando ocorre um erro de conversão
    print('Erro: favor digitar um número inteiro!')

else:
    # Executado quando não ocorre nenhum erro no try
    print('Usuário digitou um valor correto!')

    # Multiplicando o valor por 2
    resultado = valor * 2
    print(f'Resultado da multiplicação: {resultado}')

finally:
    # Executado independentemente de ocorrer um erro
    print('Execução finalizada!')