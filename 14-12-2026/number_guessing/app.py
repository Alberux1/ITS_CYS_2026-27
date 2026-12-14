""" Number Guessing Game """

import random


def number_guessing_game():
    print("Gioca a indovinare il numero")

    limite_inferiore = 1
    limite_superiore = 100
    numero_segreto = random.randint(limite_inferiore, limite_superiore)

    tentativi = 0
    indovinato = False

    print(
        f"Indovina il numero compreso tra "
        f"{limite_inferiore} e {limite_superiore}"
    )
    #ciclo di gioco
    while not indovinato:
        try:
            tentativo_utente = int(input("Indovina il numero: "))
        except ValueError:
            print("Inserisci un numero intero valido")
            continue

        if tentativo_utente < limite_inferiore or tentativo_utente > limite_superiore:
            print(
                f"Hey! Devi inserire un numero compreso tra "
                f"{limite_inferiore} e {limite_superiore}"
            )
            continue

        tentativi += 1

        if tentativo_utente < numero_segreto:
            print("Il numero è più alto")
        elif tentativo_utente > numero_segreto:
            print("Il numero è più basso")
        else:
            indovinato = True
            print(
                f"Hai indovinato il numero {numero_segreto} "
                f"in {tentativi} tentativi!"
            )


number_guessing_game()