class vehiculo:
    def __init__(self,color):
        self.color = color
    def colorr (self):
        print( f"Mi vehiculo es de color {self.color}")
    
class coche (vehiculo):
    def __init__(self, color ,run):
        super().__init__(color)
        self.run=run

    def encender (self):
        print (f"Mi vehiculo es de color  {self.color} y al momento de encender hace {self.run}")
    

Vehiculo = vehiculo("Negro")
Coche = coche("Rojo","cuchau")

Vehiculo.colorr()
Coche.colorr()
Coche.encender()
        




