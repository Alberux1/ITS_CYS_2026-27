import random

mosse = ["sasso", "carta", "forbice"]
punteggio_giocatore = 0
punteggio_computer = 0

for turno in range(1, 11):
    print(f"\nTurno {turno}")

    mossa_giocatore = input("Scegli sasso, carta o forbice: ").strip().lower()
    while mossa_giocatore not in mosse:
        print("Mossa non valida.")
        mossa_giocatore = input("Scrivi sasso, carta o forbice: ").strip().lower()

    mossa_computer = random.choice(mosse)
    print(f"Hai scelto {mossa_giocatore}; il computer ha scelto {mossa_computer}.")

    if mossa_giocatore == mossa_computer:
        print("Pareggio!")
    elif (
        (mossa_giocatore == "sasso" and mossa_computer == "forbice")
        or (mossa_giocatore == "carta" and mossa_computer == "sasso")
        or (mossa_giocatore == "forbice" and mossa_computer == "carta")
    ):
        print("Hai vinto questo turno!")
        punteggio_giocatore += 1
    else:
        print("Il computer ha vinto questo turno.")
        punteggio_computer += 1

print("\nPartita terminata!")
print(f"Punteggio finale: tu {punteggio_giocatore} - {punteggio_computer} computer")

if punteggio_giocatore > punteggio_computer:
    print("Hai vinto la partita!")
elif punteggio_giocatore < punteggio_computer:
    print("Il computer ha vinto la partita.")
else:
    print("La partita è finita in pareggio.")