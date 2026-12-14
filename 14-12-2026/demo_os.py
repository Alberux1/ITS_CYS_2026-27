import os

print(os.getcwd())  # Stampa la directory di lavoro corrente

if os.path.exists("demo_os.py"):
    print("Il file demo_os.py esiste.")

cartelle = ["cartella1", "cartella2", "cartella3"]

for cartella in cartelle:
    if not os.path.exists(cartella):
        os.makedirs(cartella)
        print(f"Cartella '{cartella}' creata.")
    else:
        print(f"Cartella '{cartella}' già esistente.")

#os.mkdir("nuova_cartella")  # Crea una nuova cartella chiamata "nuova_cartella".


os.rmdir("cartella1")  # Rimuove la cartella "cartella1" (deve essere vuota)
print(os.listdir())  # Stampa l'elenco dei file e delle cartelle nella directory corrente

print(os.getenv("HOME")) # restituisce il valore della variabile d'ambiente "HOME"
print(os.getenv("PATH")) # restituisce il valore della variabile d'ambiente "PATH"
