class docente:
    def __init__(self,nombre):
        self.nombre=nombre
    def saludar (self):
        print (f"Mi nombre es {self.nombre}")  
class investigador:
    def __init__(self , especialidad):
        self.especialidad = especialidad
    def saludarr (self):
        print(f"Mi especialidad es {self.especialidad}")
    
class profesor (docente,investigador):
    def __init__(self, nombre, especialidad):
        docente.__init__(self, nombre)
        investigador.__init__(self, especialidad)
        
Profesor=profesor ("oswaldo", "Programacion")

Profesor.saludar()
Profesor.saludarr()

print(profesor.mro())