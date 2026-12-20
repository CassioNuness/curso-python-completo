# Classe pai
class Animal:
    def __init__(self, nome, cor, especie):
        self.nome = nome
        self.cor = cor
        self.especie = especie

    def apresentar(self):
        print(f"Eu sou o {self.especie} chamado {self.nome}.")


# Classe filha: herda da classe Animal
class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} está miando: Miau!")

    def arranhar(self):
        print(f"O {self.nome} está arranhando!")

    def domestico(self):
        print(f"O {self.nome} é um gato doméstico.")

# Classe filha: herda da classe Animal
class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} está latindo: Au Au!")

    def abanar_rabo(self):
        print(f"O {self.nome} está abanando o rabo!")

    def domestico(self):
        print(f"O {self.nome} é um cachorro doméstico.")

class Elefante(Animal):
    def emitir_som(self):
        print(f"{self.nome} está trombeteando: Pruuuuuu!")

    def balancar_orelha(self):
        print(f"O {self.nome} está balançando as orelhas!")

    def selvagem(self):
        print(f"O {self.nome} é um elefante selvagem.")


gato1 = Gato("Felix", "branco", "Siamês")
gato2 = Gato("Mingau", "preto", "Persa")
gato1.apresentar()
gato1.emitir_som()
gato1.arranhar()
gato1.domestico()
gato2.apresentar()
gato2.emitir_som()
gato2.arranhar()
gato2.domestico()

cachorro1 = Cachorro("Rex", "marrom", "Labrador")
cachorro2 = Cachorro("Bolt", "preto", "Pastor Alemão")
cachorro1.apresentar()
cachorro1.emitir_som()
cachorro1.abanar_rabo()
cachorro1.domestico()
cachorro2.apresentar()
cachorro2.emitir_som()
cachorro2.abanar_rabo()
cachorro2.domestico()

elefantes = [
    Elefante("Dumbo", "cinza", "Africano"),
    Elefante("Fred", "cinza", "Asiático"),
    Elefante("Horton", "cinza", "Indiano")
]

for elefante in elefantes:
    elefante.apresentar()
    elefante.emitir_som()
    elefante.balancar_orelha()
    elefante.selvagem()
    print()  # Adiciona uma linha em branco entre os elefantes
