import csv
import sqlite3

with sqlite3.connect("games.db") as conn:
    cursor = conn.cursor()

    with open("games.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader)  # Salta l'intestazione

        publisher_univoci = set()

        for riga in reader:
            publisher = riga[2].strip()
            publisher_univoci.add(publisher)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            publisher TEXT NOT NULL
        )
    """)

    print("Publisher univoci:")
    for publisher in sorted(publisher_univoci):
        print(publisher)
        cursor.execute(
            "INSERT INTO publishers (publisher) VALUES (?)",
            (publisher,)
        )

    conn.commit()

print("Tutto ok: publisher inseriti nel database.")