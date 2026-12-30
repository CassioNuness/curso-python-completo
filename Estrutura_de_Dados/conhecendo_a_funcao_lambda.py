# Função Lambda
# É uma função anônima (sem nome próprio)
# Aceita vários argumentos, mas somente uma expressão
# Retorna automaticamente o resultado da expressão

# Criando uma função tradicional
def somar(x):
    return x + 10

# Exibindo o resultado da função tradicional
print(f'Função tradicional: {somar(2)}')

# Criando uma função lambda
somar10 = lambda x: x + 10

# Exibindo o resultado da função lambda
print(f'Função Lambda: {somar10(2)}')