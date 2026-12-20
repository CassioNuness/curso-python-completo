class Carro:
    def __init__(self, cor, ano):
        self.cor = cor
        self.ano = ano
        self.ligado = False
        self.seta = None

    def informacoes(self):
        print(f"Cor: {self.cor}")
        print(f"Ano: {self.ano}")
        print(f"Ligado: {self.ligado}")
    
    def ligar(self):
        if not self.ligado:
            self.ligado = True
            print("O carro foi ligado.")
        else:
            print("O carro já está ligado.")

    def desligar(self):
        if self.ligado:
            self.ligado = False
            print("O carro foi desligado.")
        else:
            print("O carro já está desligado.")

    def ligar_seta(self, direcao):
        if direcao.lower() in ["esquerda", "direita"]:
            self.seta = direcao.lower()
            print(f"A seta do carro foi ligada para a {self.seta}.")
        else:
            print("Direção inválida. Use 'esquerda' ou 'direita'.")

# Instanciação: criação dos objetos da classe Carro
carro1 = Carro("vermelho", 2020)
carro1.informacoes()
carro1.ligar()
carro1.desligar()
carro1.ligar_seta("esquerda")
carro1.ligar_seta("direita")
carro1.ligar_seta("frente")  # Direção inválida
