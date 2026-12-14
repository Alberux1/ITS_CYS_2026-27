import csv
import sqlite3

conn = sqlite3.connect("games.db")
cursor = conn.cursor()

with open("games.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader) # Salta l'intestazione
    for row in reader:
        game, genere, publisher, original_platform, year = row

        year = int(year.replace("", ""))# Rimuove eventuali apici e spazi e converte in intero

        cursor.execute("""
            INSERT INTO games (game, genere, publisher, original_platform, year)
            VALUES (?, ?, ?, ?, ?)
        """, (game, genere, publisher, original_platform, year))

conn.commit()
conn.close()
