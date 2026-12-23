# Classes Aninhadas (Nested Classes)
# São classes definidas dentro de outras classes.
# Permitem organizar e agrupar classes que possuem
# uma relação lógica entre si.

class Computador:
    def __init__(
            self,
            modelo,
            gpu_nome,
            gpu_memoria,
            cpu_nome,
            cpu_cores,
            cpu_clock
            ):
        self.modelo = modelo

        # Instancia os objetos das classes aninhadas.
        # Cada componente possui seus próprios atributos e métodos.
        self.gpu = self.GPU(gpu_nome, gpu_memoria)
        self.cpu = self.CPU(cpu_nome, cpu_cores, cpu_clock)

    def mostrar_configuracao(self):
        print(f'Computador: {self.modelo}')

        # Acessa os métodos dos objetos GPU e CPU.
        self.gpu.mostrar_gpu()
        self.cpu.mostrar_cpu()

    # Classe aninhada responsável pelas informações da placa de vídeo.
    class GPU:
        def __init__(self, nome, memoria_gb):
            self.nome = nome
            self.memoria_gb = memoria_gb

        def mostrar_gpu(self):
            print(f'GPU: {self.nome} - {self.memoria_gb} GB')

    # Classe aninhada responsável pelas informações do processador.
    class CPU:
        def __init__(self, nome, cores, clock_ghz):
            self.nome = nome
            self.cores = cores
            self.clock_ghz = clock_ghz

        def mostrar_cpu(self):
            print(f'CPU: {self.nome} - {self.cores} núcleos - {self.clock_ghz} GHz')


# Criando o computador e inicializando seus componentes.
pc1 = Computador('Dell XPS', 'NVIDIA RTX 4090', 24, 'Intel Core i7', 8, 4.6)

# Exibindo todas as configurações do computador.
pc1.mostrar_configuracao()