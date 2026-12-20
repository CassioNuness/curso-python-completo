#laço de repetição for

for i in range(5):
    print(i)

#O for e ultilizado quando eu sei a quantidade de vewzes que quero repetir o bloco de código.

#O while é utilizado quando eu não sei a quantidade de vezes que quero repetir o bloco de código.

senha = ''
while senha != '12345':
    senha = input('Digite a senha: ')
    if senha != '12345':
        print('Senha incorreta! Tente novamente.')
    else:
        print('Senha correta! Acesso liberado.')