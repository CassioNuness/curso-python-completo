# Funções
# Realizar uma tarefa ou calcular e retornar um valor

# Função que exibe uma mensagem diretamente no terminal
def cliente1(nome):
    print(f'Olá {nome}')


# Função que retorna uma mensagem para ser reutilizada
def cliente2(nome):
    return f'Olá {nome}'


# Executa a função e exibe a mensagem no terminal
# Como não possui return explícito, x recebe None
x = cliente1('Maria')

# Executa a função e armazena o valor retornado em y
y = cliente2('Jose')

# Exibe o valor armazenado em x
print(x)

# Exibe o valor armazenado em y
print(y)