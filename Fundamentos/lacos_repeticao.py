#laço de repetição for

for i in range(5):
    print(i)

#O laço for é utilizado principalmente quando sabemos a quantidade de repetições ou queremos percorrer uma sequência de elementos.


senha = ''
while senha != '12345':
    senha = input('Digite a senha: ')
    if senha != '12345':
        print('Senha incorreta! Tente novamente.')
    else:
        print('Senha correta! Acesso liberado.')

#O laço while é utilizado quando queremos repetir um bloco de código enquanto determinada condição for verdadeira.