class persona:
    def __init__(self,nombre):
        self.nombre = nombre
    def saludar(self):
        print(f"Hola Buenas , Mi nombre es {self.nombre}.")
    
class estudiante (persona):
    def __init__(self, nombre ,estudiarr):
        super().__init__(nombre)
        self.estudiarr=estudiarr

    def estudiar (self):
        print (f"Hola mi Nombre es {self.nombre} y quiero estudiar {self.estudiarr}.")


Persona = persona ("Oswaldo")
Estudiante = estudiante ("Nicolas","Adso")

Persona.saludar()
Estudiante.saludar()
Estudiante.estudiar()

    
       



        