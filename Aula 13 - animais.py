class AnimalSelvagem():
    def mover(self):
        print("Estou correndo")

    def come(self):
        print("Comendo")

class AnimalDomestico():
    def mover(self):
        print("estou andando")

        def getDono(self):
            return self.dono

class Cachorro(AnimalSelvagem, AnimalDomestico):
        def __init__(self, dono):
            self.dono = dono

        def late(self):
            print("Auau!")

c = Cachorro("Larry")

c.come()

c.late()