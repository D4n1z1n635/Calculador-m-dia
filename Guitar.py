class Guitarra():
    luthieria = "Souza Music"

    def __init__(self, Modelo, Madeira, Cordas, Marca):
        self.Madeira = Madeira
        self.Modelo = Modelo
        self.Marca = Marca
        self.Cordas = Cordas

    def getluthieria(self):
        return self.luthieria

    def getMadeira(self):
        return self.Madeira

    def getModelo(self):
        return self.Modelo

    def getCordas(self):
        return self.Cordas

    def getMarca(self):
        return self.Marca

    def setluthieria(self, l):
        self.luthieria = l

    def setMadeira(self, m):
        self.Madeira = m

    def setCordas(self, c):
        self.Cordas = c

    def setMarca(self, m):
        self.Marca = m

    def setModelo(self, m):
        self.Modelo = m

    def Informacoes(self):
        return f"Informações: {self.Madeira}, {self.Modelo}, {self.Marca}, {self.Cordas}"

guitar1 = Guitarra(Madeira = "Maple", Modelo="Stratocaster", Marca="Tagima", Cordas=6)
guitar2 = Guitarra(Madeira="Mogno", Modelo="Telecaster", Marca="Fender", Cordas=6)

print(guitar1.Informacoes())
print(guitar2.Informacoes())

print(guitar1.luthieria)
print(guitar2.luthieria)