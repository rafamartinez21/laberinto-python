from .componentes import Contenedor

class Habitacion(Contenedor):
    """Es un contenedor (es elemento mapa)[cite: 267]."""
    def __init__(self, num):
        super().__init__()
        self.num = num

    def entrar(self, alguien):
        print(f"{alguien} está en la Habitacion-{self.num}")
        alguien.posicion = self

    def __str__(self):
        return f"Hab-{self.num} [cite: 267, 268]"