# Função Lambda
# É uma função anônima (sem nome próprio)
# Aceita vários argumentos, mas somente uma expressão
# Pode ser utilizada dentro de outras funções

# Criando uma função tradicional
def somar(x):

    # Criando uma função lambda que adiciona 10 ao valor recebido
    func2 = lambda x: x + 10

    # Retornando o resultado da lambda multiplicado por 4
    return func2(x) * 4

# Exibindo o resultado da função
print(f'Resultado da função: {somar(2)}')