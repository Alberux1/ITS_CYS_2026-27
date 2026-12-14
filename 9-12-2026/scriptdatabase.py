import sqlite3

conn = sqlite3.connect("games.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS games (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        game TEXT NOT NULL,
        genere TEXT,
        publisher TEXT,
        original_platform TEXT,
        year INTEGER
    )
""")

conn.commit()
conn.close()