import sqlite3

class Database:
    def __init__(self, db_name='SQLite.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS people (
                user_id INTEGER PRIMARY KEY,
                username TEXT NULL,
                first_name TEXT NULL
            )
        ''')
        self.conn.commit()

    def add_user(self, user_id, username, first_name):
        self.cursor.execute('''
            INSERT OR IGNORE INTO people (user_id, username, first_name)
            VALUES (?, ?, ?)
        ''', (user_id, username, first_name))
        self.conn.commit()

    def count_users(self):
        self.cursor.execute('SELECT COUNT(*) FROM people')
        return self.cursor.fetchone()[0]

    def close(self):
        self.conn.close()