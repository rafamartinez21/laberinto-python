from laberinto.core.juego import Juego
from laberinto.elementos.componentes import Laberinto

class Director:
    """Builder: El Director."""
    def __init__(self, builder):
        self.builder = builder

    def construir_laberinto_simple(self):
        self.builder.fabricar_laberinto()
        self.builder.fabricar_habitacion(1)
        self.builder.fabricar_habitacion(2)
        self.builder.fabricar_puerta(1, 2)
        return self.builder.obtener_juego()

class LaberintoBuilder:
    """Builder: El Constructor Concreto."""
    def __init__(self):
        self.juego = Juego()
        
    def fabricar_laberinto(self):
        self.juego.laberinto = Laberinto()
        
    def fabricar_habitacion(self, num):
        from laberinto.elementos.habitacion import Habitacion
        hab = Habitacion(num)
        self.juego.laberinto.agregar_habitacion(hab)
        
    def fabricar_puerta(self, num1, num2):
        from laberinto.elementos.puerta_pared import Puerta
        hab1 = self.juego.laberinto.obtener_habitacion(num1)
        hab2 = self.juego.laberinto.obtener_habitacion(num2)
        pt = Puerta(hab1, hab2)
        # Asignación simplificada
        hab1.sur = pt
        hab2.norte = pt

    def obtener_juego(self):
        return self.juego