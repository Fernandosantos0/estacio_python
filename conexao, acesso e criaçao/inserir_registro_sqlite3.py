# Importando o módulo
import sqlite3 as conector

try:
    # Conexão com o banco e criação do cursor
    conexao = conector.connect(database = './meu_banco.db')
    cursor = conexao.cursor()
    
    # Querys para inserção de dados
    sql_insert = 'INSERT INTO Pessoa(cpf, nome, nascimento, oculos) VALUES("12345678900", "João", "2000-01-31", 1)'
    sql_insert_2 = 'INSERT INTO Pessoa VALUES("20754518779", "Fernando", "2000-03-04", 0)'
    
    # Executando as querys 
    cursor.execute(sql_insert)
    cursor.execute(sql_insert_2)
    
    # Realizado o commit da transição com sucesso
    conexao.commit()
    
    # Imprimindo a mensagem de sucesso
    print('Registrado com sucesso!')
except conector.Error as err:
    print('Ocorreu um erro ao salvar os dados no banco de dados')
    print(f'Erro: {err}')
    conexao.rollback()
finally:
    # Fechando as conexões
    if conexao:
        cursor.close()
        conexao.close() 