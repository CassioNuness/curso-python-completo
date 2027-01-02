'''
Desafio com Funções

Criar um programa que calcula a quantidade de tinta necessária
para pintar uma parede.

O usuário deverá fornecer as seguintes informações:
- Rendimento da lata de tinta
- Altura da parede
- Largura da parede

O programa deve mostrar na tela a mensagem:
"Você necessita de X latas de tinta".
'''

# Função para calcular a quantidade de tinta necessária
def calcular_tinta():

    # Recebendo os valores e aceitando vírgulas ou pontos
    rendimento = float(input('Qual é o rendimento da lata? ').replace(',', '.'))
    altura = float(input('Qual é a altura da parede? ').replace(',', '.'))
    largura = float(input('Qual é a largura da parede? ').replace(',', '.'))

    # Calculando a área da parede
    area = altura * largura 

    # Calculando a quantidade de tinta necessária
    quantidade_tinta = area / rendimento

    # Arredondando para cima caso exista uma parte decimal
    latas_necessarias = (
        int(quantidade_tinta)
        + (1 if quantidade_tinta % 1 > 0 else 0)
)
    # Exibindo os resultados
    print(f'Área da parede: {area:.2f} m²')
    print(f'Quantidade calculada: {quantidade_tinta:.2f} latas')
    print(f'Você necessita de {latas_necessarias} latas de tinta.')


# Executando a função
calcular_tinta()