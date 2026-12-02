#pokemon csv


file_pokemon = open("pokemon.csv", "r", encoding="utf-8")

nomi_pokemon = list()

for riga in file_pokemon:
    pezzi = riga.strip().split(",")

    nomi_pokemon.append(pezzi[1])


file_nomi = open("nomi_pokemon.txt", "w", encoding="utf-8")

for nome in nomi_pokemon:
    file_nomi.write(f"{nome}\n")


file_nomi.close()
print(nomi_pokemon)