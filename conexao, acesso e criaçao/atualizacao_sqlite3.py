# Importando o módulo
import sqlite3 as conector

# Estabelecendo a conexão com o bancoe 
conexao = conector.connect('./meu_banco.db')

# Habilitando a checagem de chave estrangeira
conexao.execute('PRAGMA foreign_keys = on')

# Criando o cursor
cursor = conexao.cursor()

# Definição dos comandos
comando1 = 'UPDATE Pessoa SET oculos = 1'
cursor.execute(comando1)

comando2 = 'UPDATE Pessoa SET oculos = ? WHERE cpf = 30000000099'
cursor.execute(comando2, (False,))
conexao.commit()
exit()

comando3 = 'UPDATE Pessoa SET oculos = :usa_oculos WHERE cpf = :cpf'
cursor.execute(comando3, {"usa_oculos": False, "cpf": 20000000099})

# Efetivação do comando
conexao.commit()

# Fechamento das conexões
cursor.close()
conexao.close()