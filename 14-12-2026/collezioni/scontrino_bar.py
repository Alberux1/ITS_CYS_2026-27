""" Programma per gestire uno scontrino di un bar. """


menu = {
    "Caffè": 1.50,
    "Cappuccino": 2.00,
    "Cornetto": 1.20,
    "Succo d'arancia": 2.50,
    "Panino": 3.00,
    "Spritz": 4.00,
}


scontrino = []
totale = 0.0

while True:
    print("------------MENU------------")

    for prodotto, prezzo in menu.items():
        print(f"{prodotto:15}: €{prezzo:.2f}")

    print("-" * 32)

    food = input("Aggiungi un prodotto allo scontrino (q per uscire)")

    if food.lower() == 'q': 
        break
    else:
        if food in menu:
            scontrino.append(food)
            totale += menu [food]
            print(f"aggiunto {food} allo scontrino. TOtale: €{totale:.2f}")
        else:
            print(f"Prodotto '{food}' non disponibile nel menu.")

print("-" * 32)
print("Scontrino finale:")
print("-" * 32)
for prodotto in scontrino:
    print(f"{prodotto:15}: € {menu[prodotto]:.2f}")
print("-" * 32)
print(f"Totale da pagare: €{totale:.2f}")
