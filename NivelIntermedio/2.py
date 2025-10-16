class Animal:
    def __init__(self, especie):
        self.especie = especie

class Perro(Animal):
    def __init__(self, nombre):
        super().__init__("perro")
        self.nombre = nombre
