# Adicionar coluna (atributo) a tabela Veiculo
import sqlite3 as conector

try:
    # Realizando a conexão com o banco de dados e criando o cursor
    conexao = conector.connect(database = './meu_banco.db')
    cursor = conexao.cursor()
    
    # Query para adicionar coluna (atributo) a tabela Veiculo
    sql = 'ALTER TABLE Veiculo ADD COLUMN morto REAL'
    
    # Executando a query
    cursor.execute(sql)
    
    # Realizando o commit da transação
    conexao.commit()
    
    # Imprimindo a mensagem de sucesso
    print('Coluna adicionada com sucesso')
except conector.DatabaseError as err: 
    print('Houve um erro inesperado no banco de dados')
    print(f'Erro: {err}')
    conexao.rollback()
except Exception as err: 
    print('Ocorreu um erro que não foi possível identificar')
    print(err)
    conexao.rollback()
finally:
    # Verificando se a conexao está aberta
    if conexao:
        cursor.close() # Fechando o cursor
        conexao.close() # Fechando a conexão com o banco de dados