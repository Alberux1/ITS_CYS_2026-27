from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import json

#crezione dell'app FastAPI

app = FastAPI(
    title="Esercizio FastAPI",
    description="Esercizio di esempio FastAPI",
    version="1.0.0"
)
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "Benvenuto nell'esercizio FastAPI!"}
@app.get("/automobili")
def get_automobili():

    conn = sqlite3.connect('Corso_CYS.db')

    conn.row_factory = sqlite3.Row # restituisce righe accessibili attraverso il NOME della colonna, non solo attraverso l'indice numerico

    cursor = conn.cursor()

    cursor.execute('SELECT * FROM automobili')

    rows = cursor.fetchall()

    lista_automobili = [dict(row) for row in rows] # list comprehension

    # automobili_json = json.dumps([dict(row) for row in rows])

    conn.close()
    return lista_automobili




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)