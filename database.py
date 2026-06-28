import sqlite3

def create_database():
    connection = sqlite3.connect("tasks.db")
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Tasks (
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        subject TEXT NOT NULL,
        deadline TEXT NOT NULL,
        reminder_type TEXT,
        status TEXT DEFAULT 'Pending',
        notes TEXT)""")

    connection.commit()
    connection.close()