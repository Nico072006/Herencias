class LoggerMixin:
    def log(self, mensaje):
        print(f"[LOG]: {mensaje}")

class Servicio(LoggerMixin):
    def ejecutar(self):
        self.log("Servicio en ejecución")

servicio=Servicio()

servicio.ejecutar()
