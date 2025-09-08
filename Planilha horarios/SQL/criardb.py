import sqlite3 as lite

#Conectando/Criando o banco de dados
try:
    conec = lite.connect('planinha_salas.db')
    print("Conectou com o banco de dados!")
except lite.Error as e:
    print("Erro ao conectar as banco de dados: ", e)


#Criando uma tabela para tudo 
try:
    with conec:
        tabela = conec.cursor()
        tabela.execute("""CREATE TABLE IF NOT EXISTS tabela(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       data INT,
                       sala TEXT,
                       professor TEXT,
                       curso INT
                       )""")
        print("Tabela criada com sucesso!")
except lite.Error as e:
    print(f"Erro ao criar a tabela!: {e}")





