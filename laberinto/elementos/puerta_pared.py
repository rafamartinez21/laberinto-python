from .componentes import Hoja

class Pared(Hoja):
    """Pared es un elemento del mapa que no se puede atravesar."""
    def entrar(self, alguien):
        print(f"{alguien} se ha chocado con una pared")

class Puerta(Hoja):
    """Puerta es un elemento del mapa que une dos habitaciones."""
    def __init__(self, lado1, lado2):
        self.abierta = False
        self.lado1 = lado1
        self.lado2 = lado2

    def abrir(self):
        self.abierta = True
        print(f"Abrimos Puerta-{self.lado1.num}-{self.lado2.num}")

    def cerrar(self):
        self.abierta = False
        print(f"Cerramos Puerta-{self.lado1.num}-{self.lado2.num}")

    def entrar(self, alguien):
        if self.abierta:
            if alguien.posicion == self.lado1:
                self.lado2.entrar(alguien)
            else:
                self.lado1.entrar(alguien)
        else:
            print("La puerta está cerrada")

    def es_puerta(self):
        return True