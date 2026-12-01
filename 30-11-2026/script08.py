# convertitore di unità di misura kg e lb

print("Convertitore di unità di misura kg e lb")
peso = float(input("Inserisci il peso: "))
unità = input("Inserisci l'unità di misura (kg o lb): ")

if unità == "kg":
    peso_in_lb = peso * 2.20462
    print(f"{peso} kg corrispondono a {peso_in_lb:.2f} lb")
elif unità == "lb":
    peso_in_kg = peso / 2.20462
    print(f"{peso} lb corrispondono a {peso_in_kg:.2f} kg")
else:
    print("Errore: unità di misura non valida. Inserisci 'kg' o 'lb'.")