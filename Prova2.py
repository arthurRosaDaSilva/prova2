import sqlite3 as sq

escola = sq.connect('esccola.db')
cursor = escola.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    email TEXT NOT NULL
)
""")

# cursor.execute('INSERT INTO alunos (nome,idade,email) VALUES  ("Kleber Roberto Da Rocha", "19","kleberbambam@gmail.com" )')
# cursor.execute('INSERT INTO alunos (nome,idade,email ) VALUES  ("Pyetro Martins Da Silva ", "18", "Pydasilva@gmail.com" )')
# cursor.execute('INSERT INTO alunos (nome,idade,email) VALUES  ("Lamar Jackson","17","lamarjackson@gmail.com")')

#-----------------------------------------------------------------
# cursor.execute("SELECT * FROM alunos")
# cursor.execute("UPDATE alunos SET nome = 'Ayrton Senna' WHERE nome = 'Pyetro Martins Da Silva'")
# cursor.execute("DELETE FROM alunos WHERE id = 2 ")

print(cursor.fetchall())

escola.commit()
escola.close()
