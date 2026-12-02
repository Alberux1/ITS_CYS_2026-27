# generatore di password

def genera_password(nome, cognome, numero):
    password = nome[0::2] + cognome.lower()[0::2] + str(numero)
    return password 

password1 = genera_password("Alberto", "Rossi", 1234)
print(f"La password generata è: {password1}")
