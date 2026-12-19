# operadores relacionais
# == operador de igualdade
# != operador de diferença
# > operador de maior que
# < operador de menor que
# >= operador de maior ou igual
# <= operador de menor ou igual

# operadores logicos
# and - e (um e outro)
# or - ou (um ou outro)
# not - não (nem um nem outro)

# Igual ou maior que 18 anos de idade é considerado maior de idade.

idade = int(input("Digite sua idade: "))
carteira_de_motorista = input("Você possui carteira de motorista? (sim/não) ").strip().lower()
verificador = idade >= 18 and carteira_de_motorista == "sim"

print(f"Você pode dirigir? {verificador}")