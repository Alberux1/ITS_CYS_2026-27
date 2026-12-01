# la mia prima calcolatrice python

primo = float(input("Inserisci il primo numero: "))
operatore = input("Inserisci l'operatore (+, -, *, /): ")
secondo = float(input("Inserisci il secondo numero: "))

if operatore == "+":
    risultato = primo + secondo
elif operatore == "-":
    risultato = primo - secondo
elif operatore == "*":
    risultato = primo * secondo
elif operatore == "/":
    if secondo != 0:
        risultato = primo / secondo
    else:
        risultato = "Errore: divisione per zero"
else:
    risultato = "Errore: operatore non valido"


if risultato is not None:
    print("Il risultato è:", risultato)
else:
    print("Errore: operatore non valido o divisione per zero")