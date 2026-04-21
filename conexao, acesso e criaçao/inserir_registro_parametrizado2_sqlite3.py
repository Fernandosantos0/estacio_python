# Importando os módulos
import sqlite3 as conector
from modelo import Pessoa

# Estabelecendo a conexão com o banco e criando o cursor
conexao = conector.connect('./meu_banco.db')
cursor = conexao.cursor()

# Instanciado a classe Pessoa
pessoa = Pessoa(2162033097, 'Cristina', '2006-12-24', False)

# Parâmetro
obj = {
    'cpf': pessoa.cpf,
    'nome': pessoa.nome,
    'data_nascimento': pessoa.data_nascimento,
    'usa_oculos': pessoa.usa_oculos
}

# Executando a query com parâmetro
cursor.execute(
    'INSERT INTO Pessoa(cpf, nome, nascimento, oculos) VALUES(:cpf, :nome, :data_nascimento, :usa_oculos)', 
    obj
)

# Finalizado a transação
conexao.commit()

# Fechando as conexões
cursor.close()
conexao.close()