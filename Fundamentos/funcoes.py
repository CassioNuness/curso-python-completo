# Funções são um bloco de código que pode ser reutilizado várias vezes
# ao longo do programa. Elas podem receber parâmetros de entrada e retornar
# e valores de saída.

def calcular_desconto(preco, porcentagem):
    return preco - (preco * (porcentagem / 100))

valor_final = calcular_desconto(100, 10)
print(f'Valor final com desconto: {valor_final}')  # Exibir o valor final