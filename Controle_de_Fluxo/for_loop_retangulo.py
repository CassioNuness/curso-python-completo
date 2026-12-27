# For Loop - Criando um Retângulo
# Utiliza laços aninhados para criar figuras com símbolos.

linhas = 6
colunas = 6
simbolo = "@"

# Laço externo: controla a quantidade de linhas.
for l in range(linhas):

    # Laço interno: controla a quantidade de colunas.
    for c in range(colunas):
        # end="" mantém os símbolos na mesma linha.
        print(simbolo, end="")

    # Quebra a linha após preencher todas as colunas.
    print()