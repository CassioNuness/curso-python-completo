class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos."


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo):
        super().__init__(nome, idade)
        self.cargo = cargo

    def trabalhar(self):
        return (
            f"Olá, meu nome é {self.nome}, tenho {self.idade} "
            f"anos e meu cargo é {self.cargo}."
        )


class Cliente(Pessoa):
    def __init__(self, nome, idade, saldo):
        super().__init__(nome, idade)
        self.saldo = saldo

    def comprar(self, valor_compra):
        if valor_compra <= 0:
            return f"Olá, {self.nome}, valor de compra inválido."

        elif valor_compra <= self.saldo:
            self.saldo -= valor_compra
            return (
                f"Olá, {self.nome}, sua compra de R$ {valor_compra:.2f} "
                f"foi realizada com sucesso! "
                f"Seu saldo atual é R$ {self.saldo:.2f}."
            )

        else:
            return (
                f"Olá, {self.nome}, sua compra de R$ {valor_compra:.2f} "
                f"não pôde ser realizada. Saldo insuficiente! "
                f"Seu saldo atual é R$ {self.saldo:.2f}."
            )


f1 = Funcionario("João", 27, "Analista Junior")

c1 = Cliente("Maria", 25, 1000.00)
c2 = Cliente("Pedro", 30, 500.00)

print(f1.trabalhar())
print()

print(c1.comprar(500.00))
print(c1.comprar(1000.00))
print()

print(c2.comprar(300.00))
print(c2.comprar(700.00))