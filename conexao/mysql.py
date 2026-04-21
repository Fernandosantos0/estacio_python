# CONEXÃO COM O MySQL

# Importando o módulo mysql.connector depois de ter instalado pelo PIP (Gerenciador de modulos do Python) 
import mysql.connector as conector

# Realizando a conexão
conexao = conector.connect('URL MySQL')

# Criando o cursor
cursor = conexao.cursor()

# Execução comandos: SELECT...CREATE...
cursor.execute('SQL QUERY')
cursor.fetchall()

# Efetivação do comando
conexao.commit()

# Fechamento das conexões
cursor.close()
conexao.close() 