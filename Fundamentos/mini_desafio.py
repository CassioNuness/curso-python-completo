# Calcular quantos dias um produto duraria se a pessoa usar X porções por dia, considerando que o produto tem Y porções.

porcoes_por_dia = int(input("Quantas porções você consome por dia? "))
total_porcoes = int(input("Quantas porções o produto possui? "))

dias = total_porcoes // porcoes_por_dia
porcoes_restantes = total_porcoes % porcoes_por_dia

print(f"O produto durará {dias} dias completos.")
print(f"Você consome {porcoes_por_dia} porções por dia.")
print(f"Sobrarão {porcoes_restantes} porções.")