'''
Desafio com Sets

Criar um programa que gera 3 listas de acordo
com as seguintes necessidades:

Lista 1 - Funcionários que têm carro e trabalham à noite.
Lista 2 - Funcionários que têm carro e trabalham durante o dia.
Lista 3 - Funcionários que não têm carro.
'''

# Lista de todos os funcionários
funcionarios = ['Ana', 'Marcos', 'Alice', 'Pedro', 'Sophia', 'Bruno', 'Melissa']

# Funcionários do turno diurno
turno_dia = ['Ana', 'Marcos', 'Alice', 'Melissa']

# Funcionários do turno noturno
turno_noite = ['Pedro', 'Sophia', 'Bruno']

# Funcionários que possuem carro
tem_carro = ['Marcos', 'Alice', 'Bruno', 'Melissa']


# ==========================================

# Lista 1 - Funcionários que têm carro e trabalham à noite
lista_1 = list(set(tem_carro) & set(turno_noite))
print(f'Funcionários que têm carro e trabalham à noite: {lista_1}')

# Lista 2 - Funcionários que têm carro e trabalham durante o dia
lista_2 = list(set(tem_carro) & set(turno_dia))
print(f'Funcionários que têm carro e trabalham durante o dia: {lista_2}')

# Lista 3 - Funcionários que não têm carro
lista_3 = list(set(funcionarios) - set(tem_carro))
print(f'Funcionários que não têm carro: {lista_3}')