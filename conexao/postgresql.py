# CONEXÃO COM O PostgreSQL

import psycopg2 as conector

# Abertura de conexão
conexao = conector.connect('URL PostgreSQL')

# Aquisição de cursor
cursor = conexao.cursor()

# Execução comandos: SELECT...CREATE...
cursor.execute('SQL QUERY')
cursor.fetchall()

# Efetivação do comando
conexao.commit()

# Desfazendo todas as operações
# conexao.rollback()

# Fechamento das conexões
cursor.close()
conexao.close()