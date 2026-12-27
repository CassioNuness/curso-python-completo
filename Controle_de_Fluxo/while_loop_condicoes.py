# While Loop - Criando condições
# Aplica um acréscimo de 10% aos produtos a partir de R$ 20.

# Aceita valores decimais com vírgula ou ponto.
valor = float(input('Digite o valor do seu produto em R$: ').replace(',', '.'))

while valor >= 20:
    # Acrescenta 10% ao valor do produto.
    valor = (valor * 0.10) + valor

    # Exibe o valor final com duas casas decimais.
    print(f'O valor final do seu produto será de R$ {valor:.2f}')

    # Encerra o laço após aplicar o acréscimo.
    break