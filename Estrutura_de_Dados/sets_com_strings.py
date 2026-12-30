# Criando três sets de strings
set1 = {'a', 'b', 'c'}
set2 = {'a', 'd', 'e'}
set3 = {'c', 'd', 'f'}

# União: combina os elementos sem duplicatas
set4 = set1.union(set2)
print(f'União: {set4}')

# Diferença: elementos do set1 que não existem no set3
set4 = set1.difference(set3)
print(f'Diferença: {set4}')

# Interseção: elementos em comum entre os dois sets
set4 = set1.intersection(set2)
print(f'Interseção: {set4}')

# Diferença simétrica: elementos que não são compartilhados
set4 = set1.symmetric_difference(set3)
print(f'Diferença simétrica: {set4}')