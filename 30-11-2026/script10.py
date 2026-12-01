#and, or, not

utente_attivo = True    
password_corretta = True
account_bloccato = False

# per accedere servono tutte e tre le condizioni vere

accesso_consentito = utente_attivo and password_corretta and not account_bloccato



porta = 443
servizio_attivo = False

if (porta == 443 or porta == 8080) and servizio_attivo:
    print("Connessione sicura")