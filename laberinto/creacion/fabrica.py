from laberinto.elementos.habitacion import Habitacion
from laberinto.elementos.puerta_pared import Puerta, Pared
from laberinto.elementos.bomba import Bomba

class FabricaLaberinto:
    """Abstract Factory: Interfaz base para crear familias de elementos."""
    
    def fabricar_habitacion(self, num):
        return Habitacion(num)

    def fabricar_puerta(self, lado1, lado2):
        return Puerta(lado1, lado2)

    def fabricar_pared(self):
        return Pared()

    def fabricar_bomba(self):
        return Bomba()

class FabricaBombas(FabricaLaberinto):
    """Fabrica Concreta: Variante del juego donde las paredes son peligrosas."""
    
    def fabricar_pared(self):
        # Aquí mezclamos el patrón Factory con el Decorator
        # En vez de una pared normal, fabricamos una pared recubierta con una bomba
        pared_normal = Pared()
        pared_explosiva = Bomba()
        pared_explosiva.componente = pared_normal
        return pared_explosiva