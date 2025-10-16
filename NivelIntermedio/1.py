class Animal:
    def __init__(self, correr, saltar, olfatear, jugar):
        self.correr = correr
        self.saltar = saltar
        self.olfatear = olfatear
        self.jugar = jugar


class Mamifero(Animal):
    def __init__(self, correr, saltar, olfatear, jugar, lechee):
        super().__init__(correr, saltar, olfatear, jugar)
        self.lechee = lechee

    def leche(self):
        print (f"Este mamífero produce {self.lechee}")


class Perro(Mamifero):
    def __init__(self, correr, saltar, olfatear, jugar, lechee, tipoo):
        super().__init__(correr, saltar, olfatear, jugar, lechee)
        self.tipoo = tipoo

    def tipo(self):
        print( f"Este perro es de tipo {self.tipoo}")



animall = Animal("rápido", "alto", "fino", "mucho")
mamiferoo = Mamifero("rápido", "alto", "fino", "mucho", "leche materna")
perroo = Perro("rápido", "alto", "fino", "mucho", "leche materna", "Golden Retriever")


print(animall.correr)        
mamiferoo.leche()     
perroo.tipo()       