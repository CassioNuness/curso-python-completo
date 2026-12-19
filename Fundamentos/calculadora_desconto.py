# Programa de cálculo de desconto

valor_produto = float(input("Qual é o valor do produto? R$ "))
desconto = float(input("Informe a porcentagem de desconto (sem o símbolo %): "))

# Calculando o valor do desconto
valor_desconto = valor_produto * (desconto / 100)

# Calculando o valor final do produto
valor_final = valor_produto - valor_desconto

# Exibindo os resultados
print(f"Valor original: R$ {valor_produto:.2f}")
print(f"Desconto: {desconto}%")
print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")