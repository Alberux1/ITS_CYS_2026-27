# ciclo while

gira = True

lista_spesa = []

while gira:
    spesa = input("cosa vuoi acquistare? (Q per uscire) ") .upper()
    if spesa != "Q":
        lista_spesa.append(spesa.strip())
    else:
        gira = False

print("------------")
print("la tua lista della spesa è:")
print("------------")

for prodotto in lista_spesa:
    print(prodotto)


print("------------")
 