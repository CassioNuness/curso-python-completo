# Operadores Lógicos
# and (E): retorna True quando ambas as condições são verdadeiras.
# or (OU): retorna True quando pelo menos uma condição é verdadeira.
# not (NÃO): inverte o valor lógico (True para False e vice-versa).

renda_acima_5mil = True
nome_limpo = True

if renda_acima_5mil and nome_limpo:
    print('Financiamento aprovado')
else:
    print('Financiamento negado')