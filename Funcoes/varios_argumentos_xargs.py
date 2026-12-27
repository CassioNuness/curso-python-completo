# Funções
# Vários argumentos (xargs) identificando os parâmetros

# Criando uma função que recebe diferentes tipos de dados
# utilizando argumentos nomeados (**kwargs)

def agencia(**carro):
    # Retorna os argumentos recebidos em um dicionário
    return carro


# Chamando a função com argumentos nomeados
print(agencia(marca='Gol', cor='Branca', motor=1.0, placa='AWEF1358'))