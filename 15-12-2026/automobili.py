"""client per la tabella automobili"""

import json
import sqlite3

conn = sqlite3.connect('Corso_CYS.db')

cursor = conn.cursor()

cursor.execute('SELECT * FROM automobili')

rows = cursor.fetchall()

colonne = ['id', 'marca', 'modello', 'clindrata', 'posti', 'prezzo']

lista_automobili =[dict(zip(colonne, ro)) for row in rows]


automobili_json = json.dumps(lista_automobili, indent=4)

print(automobili_json)


#print(type(rows))


#for row in rows:
 #   print(type(row))

#conn.close()