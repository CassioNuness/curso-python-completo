# Sistema de escola

# Classe pai
class Escola:
    def __init__(self, nome, idade, status):
        self.nome = nome
        self.idade = idade
        self.status = status

    def apresentar(self):
        return (
            f"Olá, meu nome é {self.nome} "
            f"e tenho {self.idade} anos."
        )

    def verificar_status(self):
        if self.status:
            return "Status: Ativo"
        else:
            return "Status: Inativo"


# Classes filhas
class Aluno(Escola):
    def __init__(self, nome, idade, status, ano):
        super().__init__(nome, idade, status)
        self.ano = ano

    def apresentar(self):
        return (
            f"{super().apresentar()} "
            f"Estou no {self.ano}º ano."
        )


class Professor(Escola):
    def __init__(self, nome, idade, status, materia):
        super().__init__(nome, idade, status)
        self.materia = materia

    def apresentar(self):
        return (
            f"{super().apresentar()} "
            f"Sou professor de {self.materia}."
        )


class Assistente(Escola):
    def __init__(self, nome, idade, status, bloco):
        super().__init__(nome, idade, status)
        self.bloco = bloco

    def apresentar(self):
        return (
            f"{super().apresentar()} "
            f"Trabalho como Assistente no {self.bloco}."
        )


# Instanciando os objetos
a1 = Aluno(
    nome="Marcos", idade=12, status=True, ano=8
)

p1 = Professor(
    nome="Roberto", idade=34, status=True,
    materia="Matemática"
)

as1 = Assistente(
    nome="Ana Julia", idade=29, status=False,
    bloco="Bloco B"
)


# Exibindo as informações
print(a1.apresentar())
print(a1.verificar_status())
print()

print(p1.apresentar())
print(p1.verificar_status())
print()

print(as1.apresentar())
print(as1.verificar_status())