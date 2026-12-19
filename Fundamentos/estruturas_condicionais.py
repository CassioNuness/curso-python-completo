idade = int(input("Qual é a sua idade? "))
autorizacao_pais = input("Você tem autorização dos seus pais? (sim/não) ")

if idade >= 18:
    print("Você é maior de idade e pode acessar o conteúdo.")
elif idade < 18 and autorizacao_pais == "sim":
    print("Acesso ao sistema liberado via autorização dos pais.")
else:
    print("Você não tem autorização para acessar o conteúdo.")