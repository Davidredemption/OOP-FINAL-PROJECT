import sqlite3

connection = sqlite3.connect("tasks.db")
cursor = connection.cursor()

print("Yey! Connected to SQLite successfully!")

connection.close()