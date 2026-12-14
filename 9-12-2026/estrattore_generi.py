import csv
import sqlite3



with sqlite3.connect("games.db") as conn:
    cursor = conn.cursor()

    with open("games.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # Salta l'intestazione del file CSV

        generi_univoci = set()  # Insieme per memorizzare i generi univoci

        for riga in reader:
            game, genere, publisher, original_platform, year = riga
            generi_univoci.add(genere)  # Aggiunge il genere all'insieme


        cursor.execute("""
            CREATE TABLE IF NOT EXISTS generi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                genere TEXT NOT NULL
            )
        """)    



    # Stampa i generi univoci
    print("Generi univoci:")
    for genere in generi_univoci:
        print(genere)
        cursor.execute("INSERT INTO generi (genere) VALUES (?)", (genere,))

    conn.commit()

print("Tutto ok: generi univoci inseriti nel database con successo.")
