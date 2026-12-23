# Polimorfismo
# Polimorfismo significa "muitas formas".
# Permite utilizar o mesmo método em diferentes classes,
# mas com comportamentos e implementações diferentes.


# Classe pai
class Personagens:
    def __init__(self, nome, acao):
        self.nome = nome
        self.acao = acao

    def apresentar(self):
        return f"Eu sou um {self.nome}."

# Classes filhas
class Guerreiro(Personagens):
    def falar(self):
        return "Eu sou um guerreiro forte e destemido!"

    def atacar(self):
        return f"O {self.nome} atacou com {self.acao}!"

class Mago(Personagens):
    def falar(self):
        return "Eu sou um mago sábio e poderoso!"

    def atacar(self):
        return f"O {self.nome} conjurou {self.acao}!"

class Arqueiro(Personagens):
    def falar(self):
        return "Eu sou um arqueiro rápido e destemido!"

    def atacar(self):
        return f"O {self.nome} disparou {self.acao}!"       


# Criando os objetos
personagens = [
    Guerreiro("Guerreiro", "uma espada"),
    Mago("Mago", "uma bola de fogo"),
    Arqueiro("Arqueiro", "uma flecha")
]

# Exibindo as informações
for personagem in personagens:
    print(personagem.apresentar())
    print(personagem.falar())
    print(personagem.atacar())
    print() # Adiciona uma linha em branco entre os personagens