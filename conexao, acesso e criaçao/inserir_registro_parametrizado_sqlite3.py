# Importando o modulo de conexão do banco e a classe Pessoa
import sqlite3 as conector
from classe_pessoa import Pessoa

# Abertura de conexão e aquisição do cursor
conexao = conector.connect('./meu_banco.db')
cursor = conexao.cursor()

# Instanciado uma nova classe
pessoa = Pessoa(10000000099, 'Maria', '1990-01-31', False)

# Definição de um comando com query parameter
sql_insert_params = 'INSERT INTO Pessoa(cpf, nome, nascimento, oculos) VALUES(?, ?, ?, ?)'

# Executando a query com parâmetros
cursor.execute(sql_insert_params, (pessoa.cpf, pessoa.nome, pessoa.data_nascimento, pessoa.usa_oculos))
# cursor.execute(sql_insert_params, {pessoa.cpf, pessoa.nome, pessoa.data_nascimento, pessoa.usa_oculos})

# Efetivação do comando
conexao.commit()

#Fechamento das conexões
cursor.close()
conexao.close()