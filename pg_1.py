import sqlite3

connection = sqlite3.connect('my_db.db')
cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
id INTEGER PRIMARY KEY,
ussername TEXT NOT NULL,
email TEXT NOT NULL,
age INTEGER 
)
''')
connection.commit()

cursor.execute('CREATE INDEX idx_email ON Users (email)')
connection.commit()

cursor.execute('INSERT INTO Users (ussername, email, age) VALUES (?, ?, ?)', ('newuser', 'newuser@example.com' 28))
connection.commit()

cursor.execute('UPDATE Users SET age = ? WHERE username = ?', (29, 'newuser'))
connection.commit()

cursor.execute('DELETE FROM Users WHERE username =?', ('newuser',))
connection.commit()

connection.close()