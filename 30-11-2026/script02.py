# tipi di dato e conversione (casting)

eta = "25"  

print("tipo di dato di eta:", type(eta))

eta = int(eta)
eta += 1
print("Età del presidente:", eta)


temperatura = 36.5
print("tipo di dato di temperatura:", type(temperatura))

temperatura = float(temperatura)
print("temperatura:", temperatura)
print("tipo di dato di temperatura:", type(temperatura))

utente_verificato = bool(0)
print("utente_verificato:", utente_verificato)
print("tipo di dato di utente_verificato:", type(utente_verificato))


file_not_found = str(404)
print("file_not_found:", file_not_found)
print("tipo di dato di file_not_found:", type(file_not_found))