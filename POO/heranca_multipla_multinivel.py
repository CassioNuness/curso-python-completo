# Herança Múltipla e Multinível

# Classe pai principal
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def viver(self):
        return f"O {self.nome} está vivendo na natureza."


# Classes intermediárias
class Predador(Animal):
    def predar(self):
        return "Este animal está caçando a presa!"


class Presa(Animal):
    def fugir(self):
        return "Este animal está sendo caçado!"


# Classes filhas
class Coelho(Presa):
    def apresentar(self):
        return (
            f"Olá, eu sou o {self.nome} "
            f"e estou fugindo do predador."
        )


class Tigre(Predador):
    def apresentar(self):
        return (
            f"Olá, eu sou o {self.nome} "
            f"e estou caçando a presa."
        )


class Golfinho(Predador, Presa):
    def apresentar(self):
        return (
            f"Olá, eu sou o {self.nome} "
            f"e posso ser predador e presa."
        )


coelho1 = Coelho("Coelho Branco")
tigre1 = Tigre("Tigre Veloz")
golfinho1 = Golfinho("Golfinho Esperto")

print(coelho1.apresentar())
print(coelho1.fugir())
print(coelho1.viver())
print()

print(tigre1.apresentar())
print(tigre1.predar())
print(tigre1.viver())
print()

print(golfinho1.apresentar())
print(golfinho1.predar())
print(golfinho1.fugir())
print(golfinho1.viver())
