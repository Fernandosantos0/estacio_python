# Criar a classe Pessoa
class Pessoa:
    def __init__(self, cpf, nome, data_nascimento, usa_oculos):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.usa_oculos = usa_oculos
        self.veiculos = []

# Criar a classe Marca   
class Marca:
    def __init__(self, id, nome, sigla):
        self.id = id
        self.nome = nome
        self.sigla = sigla
        
# Criar a classe Veiculo      
class Veiculo:
    def __init__(self, placa, ano, motor, proprietario, marca):
        self.placa = placa
        self.ano = ano
        self.motor = motor
        self.proprietario = proprietario
        self.marca = marca