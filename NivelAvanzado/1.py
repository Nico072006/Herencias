from abc import ABC, abstractmethod
import math

class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        print(f"El área del rectángulo es: {self.base * self.altura}")


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        print(f"El área del círculo es: {math.pi * (self.radio ** 2)}")


rect = Rectangulo(5, 3)
circ = Circulo(4)

rect.area()   
circ.area()   
