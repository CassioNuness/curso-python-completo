class Pessoa:
    def __init__(self, nome, idade, cargo):
        self.nome = nome
        self.idade = idade
        self.cargo = cargo

    def informacoes(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Cargo: {self.cargo}")
    
    def promover(self, novo_cargo):
        self.cargo = novo_cargo
        print(f"{self.nome} foi promovido(a) para o  cargo de: {self.cargo}.")

    def atualizar_idade(self, nova_idade):
        if nova_idade > self.idade:
            self.idade = nova_idade
            print(f"A idade de {self.nome} foi atualizada para {self.idade}.")
        else:
            print(f"A idade de {self.nome} não pode ser atualizada para um valor menor ou igual à idade atual.")
        


colaborador1 = Pessoa("João", 30, "Desenvolvedor")
colaborador2 = Pessoa("Maria", 25, "Designer")

colaborador1.informacoes()
colaborador2.informacoes()
colaborador1.promover("Líder de Desenvolvimento")
colaborador1.atualizar_idade(31)
colaborador1.atualizar_idade(29)  # Tentativa de atualizar para uma idade menor