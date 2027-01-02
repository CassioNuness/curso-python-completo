'''
Desafio com If e Elif

Criar um programa que calcula o IMC
(Índice de Massa Corporal).

O usuário deverá fornecer as seguintes informações:
- Altura em centímetros (cm)
- Peso em quilogramas (kg)

O programa deverá calcular o IMC e apresentar
a classificação correspondente.
'''

# Classificação do IMC apresentada pelo professor

# Menor que 18,5      - Magreza
# Entre 18,5 e 24,9   - Normal
# Entre 25,0 e 29,9   - Sobrepeso
# Entre 30,0 e 39,9   - Obesidade
# A partir de 40,0   - Obesidade grave


# Solicitando altura e peso do usuário
altura_cm = float(input('Informe sua altura em centímetros: ').replace(',', '.'))
peso_kg = float(input('Informe seu peso em quilogramas: ').replace(',', '.'))

# Convertendo a altura de centímetros para metros
altura_m = altura_cm / 100

# Calculando o IMC
imc = peso_kg / (altura_m ** 2)  # ** representa potenciação (altura ao quadrado)

# Classificando o IMC
if imc < 18.5:
    classificacao = 'Magreza'
elif 18.5 <= imc < 25:
    classificacao = 'Normal'
elif 25 <= imc < 30:
    classificacao = 'Sobrepeso'
elif 30 <= imc < 40:
    classificacao = 'Obesidade'
else:
    classificacao = 'Obesidade grave'

# Exibindo o resultado
print(f'Seu IMC é: {imc:.2f}')
print(f'Classificação: {classificacao}')