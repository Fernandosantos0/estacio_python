# Importando o módulo
import sqlite3 as conector

try:
    # Realizando a conexão com o banco de dados e criando o cursor
    conexao = conector.connect('./meu_banco.db')
    cursor = conexao.cursor()

    comando = '''CREATE TABLE IF NOT EXISTS Marca (
        id INTEGER NOT NULL,
        nome TEXT NOT NULL,
        sigla CHARACTER(2) NOT NULL,
        PRIMARY KEY(id)
        );'''
        
    # Executar o comando
    cursor.connection(comando)

    # Transação concluída com sucesso
    conexao.commit()
    
    # Mensagem de sucesso
    print('Tabela criada com sucesso!')
except conexao.DatabaseError as err:
    print(f'Ocorreu um erro inesperado: ${err}')
    conexao.rollback()
except conexao.ProgrammingError as err:
    print('Ocorreu um erro de programação.')
    print(f'Erro: {err}')
    conexao.rollback()
finally:
    if conexao:
        cursor.close()
        conexao.close()