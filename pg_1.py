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

cursor.execute('SELECT * FROM Users')
users = cursor.fetchall()
for user in users:
	print(user)

cursor.execute('INSERT INTO Users (ussername, email, age) VALUES (?, ?, ?)', ('newuser', 'newuser@example.com', 28))
connection.commit()

cursor.execute('SELECT * FROM Users')
users = cursor.fetchall()
for user in users:
	print(user)

cursor.execute('UPDATE Users SET age = ? WHERE ussername = ?', (29, 'newuser'))
connection.commit()

cursor.execute('SELECT * FROM Users')
users = cursor.fetchall()
for user in users:
	print(user)

cursor.execute('DELETE FROM Users WHERE ussername =?', ('newuser',))
connection.commit()

cursor.execute('SELECT * FROM Users')
users = cursor.fetchall()
for user in users:
	print(user)

first_user = cursor.fetchone()
print(first_user)

first_five_user = cursor.fetchmany(5)
print(first_five_user)

all_user = cursor.fetchall()
print(all_user)

connection.close()