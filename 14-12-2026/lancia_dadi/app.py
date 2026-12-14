NUM_LANCI = 10000000
vittorie = 0

def lancia_dado():
    import random
    return random.randint(1, 6)


for i in range(NUM_LANCI):
    
    dado1 = lancia_dado()
    dado2 = lancia_dado()
    

    if dado1 == dado2:
        print(f"hai vinto con una coppia di {dado1}!")
        vittorie += 1
    else:
        print(f"non hai vinto, sono usciti {dado1} e {dado2}")


percentuale = vittorie / NUM_LANCI * 100
print(f"hai giocato {NUM_LANCI} volte,")
print(f"hai vinto {vittorie} volte")
print(f"la percentuale di vittorie è: {percentuale:.2f}%")
end = time.time()
print(f"tempo impiegato: {end - start:.2f} secondi")