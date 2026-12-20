# Classe: modelo utilizado para criar objetos do tipo Casa
class Casa:

    # Construtor: inicializa os atributos do objeto
    def __init__(self, cor, quartos, banheiros):
        # Atributos da classe (características de cada objeto)
        self.cor = cor
        self.quartos = quartos
        self.banheiros = banheiros

    # Método: exibe a cor da casa
    def mostrar_cor(self):
        print(f"A cor da casa é {self.cor}")

    # Método: exibe a quantidade de quartos
    def mostrar_quartos(self):
        print(f"Esta casa tem {self.quartos} quartos")

    # Método: exibe a quantidade de banheiros
    def mostrar_banheiros(self):
        print(f"Esta casa tem {self.banheiros} banheiros")

    # Método: adiciona um quarto ao objeto
    def adicionar_quarto(self):
        self.quartos += 1
        print(f"Esta casa tem {self.quartos} quartos.")

    # Método: altera a cor da casa
    def pintar_casa(self, nova_cor):
        print(f"Pintando a casa de {self.cor} para {nova_cor}")
        self.cor = nova_cor


# Instanciação: criação dos objetos da classe Casa
casa1 = Casa("azul", 3, 2)
casa2 = Casa("vermelha", 2, 1)

# Exibição e alteração das informações da casa 1
print("\nCasa 1:")
casa1.mostrar_cor()
casa1.mostrar_quartos()
casa1.mostrar_banheiros()
casa1.adicionar_quarto()
casa1.pintar_casa("branca")

# Exibição das informações da casa 2
print("\nCasa 2:")
casa2.mostrar_cor()
casa2.mostrar_quartos()
casa2.mostrar_banheiros()