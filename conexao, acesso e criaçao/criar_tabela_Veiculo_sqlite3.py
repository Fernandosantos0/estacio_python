# Importando o módulo
import sqlite3 as conector

# Estabelecendo a conexão com o banco de dados e criando cursor
conexao = conector.connect('./meu_banco.db')
cursor = conexao.cursor()

# Query para criar uma nova tabela
comando = '''CREATE TABLE IF NOT EXISTS Veiculo (
        placa CHARACTER(7) NOT NULL,
        ano INTEGER NOT NULL,
        cor TEXT NOT NULL,
        proprietario INTEGER NOT NULL,
        marca INTEGER NOT NULL,
        PRIMARY KEY(placa),
        FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf)
    );'''
    
# Executando a query SQL
cursor.execute(comando)

# Transação realizada com sucesso
conexao.commit()

# Fechando as conexões
cursor.close()
conexao.close()