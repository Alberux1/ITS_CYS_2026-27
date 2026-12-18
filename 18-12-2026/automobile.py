"""modello di automobile"""

class Automobile:

    proprietario = "GLS"

    def __init__(self, marca=None, modello=None, colore=None, velocita=0):
        self.marca = marca
        self.modello = modello
        self.colore = colore
        self.velocita = velocita



    def accendiMotore(self):
        print(f"Automobile {self.marca} {self.modello} accesa")

    def spegni(self):
        print(f"Motore dell'automobile {self.marca} {self.modello} spento")

    def accelera(self):
        print(f"Automobile {self.marca} {self.modello} accelerata a {self.velocita}")

    def accelera(self, incremento):
        self.velocita += incremento
        print(f"Automobile {self.marca} {self.modello} accelerata a {self.velocita}")


a1 = Automobile(marca="Fiat", modello="Panda", colore="Rosso")
a2 = Automobile(marca="Toyota", modello="Corolla", colore="Bianco")

a1.accendiMotore()
a1.accelera(50)
a1.accelera(20)


a2.accendiMotore()
a2.spegniMotore()