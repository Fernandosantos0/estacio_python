# Importando o módulo do sqlite3
import sqlite3 as conector

# Trabalhando com tratamento de erro
try:
    # Realizando a conexâo 
    conexao = conector.connect(database = './meu_banco.db')
    cursor = conexao.cursor()
    
    # Query para apagar tabela
    sql_drop_table = 'DROP TABLE Veiculo'
    
    # Executando o comando para apagar a tabela Veiculo
    cursor.execute(sql_drop_table)
    
    # Query para criar tabela
    sql_create_table = 'CREATE TABLE IF NOT EXISTS Veiculo(\
            placa CHARACTER(7) NOT NULL,\
            ano INTEGER NOT NULL,\
            cor TEXT NOT NULL,\
            motor REAL NOT NULL,\
            proprietario INTEGER NOT NULL,\
            marca INTEGER NOT NULL,\
            PRIMARY KEY(placa),\
            FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf),\
            FOREIGN KEY(marca) REFERENCES Marca(id)\
        )'
        
    # Executando o comando para criar a tabela Veiculo
    cursor.execute(sql_create_table)
    
    # Realizando a transação
    conexao.commit()   
    
    # Imprimindo a mensagem de sucesso
    print('Operação realizado com sucesso')
except conector.DatabaseError as err:
    print('Houve um erro ao realizar a operação')
    print(f'Erro: {err}')
finally:
    # Fechando as conexões com o banco, caso ela esteja aberta
    if conexao:
        cursor.close()
        conexao.close()