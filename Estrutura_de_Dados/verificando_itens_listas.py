# Solicitando ao cliente a cor desejada
# strip() - Remove espaços no início e no final do texto
# lower() - Converte todas as letras para minúsculas

cor_cliente = input('Digite a cor desejada: ').strip().lower()

# Lista de cores disponíveis em estoque
cores = ['amarelo', 'verde', 'azul', 'vermelho']

# O operador in verifica se um elemento existe na lista
if cor_cliente in cores:
    print('Temos esta cor em estoque!')
else:
    print('Não temos esta cor em estoque.')