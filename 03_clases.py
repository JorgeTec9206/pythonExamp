#clases
class Coche:
    tipo = "vehículo de cuatro ruedas"

    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
    
    def arrancar(self):
        print(f"El coche {self.marca} {self.modelo} está arrancando.")

mi_coche = Coche("Toyota", "Corolla", "Rojo")
mi_coche.arrancar()

coche_de_peheral = Coche("Ford", "Mustang", "Amarillo")
coche_de_peheral.arrancar()