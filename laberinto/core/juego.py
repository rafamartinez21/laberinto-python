class Juego:
    """Juego es la clase principal del juego del laberinto."""
    def __init__(self):
        self.laberinto = None
        self.bichos = []
        self.person = None

    def agregar_personaje(self, nombre):
        from .ente import Personaje
        self.person = Personaje(nombre)
        self.person.juego = self
        hab1 = self.laberinto.obtener_habitacion(1)
        if hab1:
            hab1.entrar(self.person)

    def abrir_puertas(self):
        # Usamos el patrón Iterator para abrir todas a la vez
        self.laberinto.recorrer(lambda x: x.abrir() if x.es_puerta() else None)

    def buscar_personaje(self, bicho):
        if self.person and bicho.posicion == self.person.posicion:
            return self.person
        return None