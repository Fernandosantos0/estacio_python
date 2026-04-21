# Importando o módulo sqlite3
import sqlite3 as conector

try:
    # Abertura de conexão e aquisição de cursor
    # conexao = conector.connect(database = './meu_banco.db', timeout = 5000)
    conexao = conector.connect('./meu_banco.db')
    cursor = conexao.cursor()

    # Execução de umm comando: SELECT... CREATE...
    comando = '''CREATE TABLE IF NOT EXISTS Pessoa (
                    cpf INTEGER NOT NULL,
                    nome TEXT NOT NULL,
                    nascimento DATE NOT NULL,
                    oculos BOOLEAN NOT NULL,
                    PRIMARY KEY(cpf)
    );'''

    cursor.execute(comando)

    # Efetivação do comando
    conexao.commit()

except conector.DatabaseError as err:
    print(f'Ocorreu um erro no banco de dados {err}')
    conexao.rollback()
finally:
    # Fechamento das conexões
    if conexao:
        cursor.close()
        conexao.close()
