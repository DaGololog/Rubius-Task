import sqlite3

conn = sqlite3.connect('tasks.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT)')
conn.commit()

while True:
    cmd = input().strip()
    if cmd == 'add':
        title = input('Название: ')
        c.execute('INSERT INTO tasks (title) VALUES (?)', (title,))
        conn.commit()
        print('Готово')
    elif cmd == 'list':
        for row in c.execute('SELECT id, title FROM tasks'):
            print(f'{row[0]}. {row[1]}')
    elif cmd == 'del':
        try:
            c.execute('DELETE FROM tasks WHERE id = ?', (int(input('ID: ')),))
            conn.commit()
            print('Готово')
        except:
            print('Ошибка')
    else:
        print('add, list, del')
