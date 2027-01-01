# Tratamento de erros (Try e Except)
# Evita que determinados erros interrompam o programa
# Permite exibir mensagens de erro personalizadas

try:
    # Criando uma lista de letras
    letras = ['a', 'b', 'c']

    # Tentando acessar um índice inexistente
    print(f'Letra selecionada: {letras[3]}')

except IndexError:
    # Exibindo uma mensagem caso o índice não exista
    print('Erro: o índice informado não existe!')

# Demonstrando que o programa continua normalmente
print('Programa finalizado com sucesso.')