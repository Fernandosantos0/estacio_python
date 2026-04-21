# CONEXÃO COM O SQLite

# Importando o modulo do sqlite3 (Esse módulo já está definida na própria linguagem)
import sqlite3 as conector

# Abertura de conexão
conexao = conector.connect('URL SQLite')

# Aquisição de um cursor
cursor = conexao.cursor()

# Execução comando: SELECT..CREATE...
cursor.execute('SQL QUERY')
cursor.fetchall()

# Efetivação do comando
conexao.commit()

# Desfazendo todas as operações
# conexao.rollback()

# Fechamento das conexões
cursor.close()
conexao.close()