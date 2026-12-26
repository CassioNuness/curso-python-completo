# Nested Loops (Laços Aninhados)
# Outer Loop: laço externo.
# Inner Loop: laço interno.
# O laço interno executa todas as suas iterações
# antes de o laço externo avançar para o próximo valor.

# Percorre as tabuadas de 1 a 10.
for x in range(1, 11):
    print(f'Tabuada do {x}')

    # Percorre os multiplicadores de 1 a 10.
    for y in range(1, 11):
        print(f'{x} x {y} = {x * y}')

    # Adiciona uma linha em branco entre as tabuadas.
    print()