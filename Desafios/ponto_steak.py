'''
Desafio com If, Elif e Else

Criar um programa que, dependendo da temperatura (em Celsius)
do steak, retorne o ponto de cozimento em português.
O usuário deverá fornecer a temperatura.

Temperaturas - Cozimento

120°F ou 48°C - Rare (Selada)
130°F ou 54°C - Medium rare (Ao ponto para o mal)
140°F ou 60°C - Medium (Ao ponto)
150°F ou 65°C - Medium well (Ao ponto para o bem)
160°F ou 71°C - Well done (Bem passada)
'''

# Solicitando a temperatura da carne
temperatura = float(input('Informe a temperatura do steak em Celsius: '))

# Verificando o ponto de cozimento
if temperatura < 48:
    print('Cozinhar por mais alguns minutos')

elif temperatura < 54:
    print('Rare (Selada)')

elif temperatura < 60:
    print('Medium rare (Ao ponto para o mal)')

elif temperatura < 65:
    print('Medium (Ao ponto)')

elif temperatura < 71:
    print('Medium well (Ao ponto para o bem)')

else:
    print('Well done (Bem passada)')