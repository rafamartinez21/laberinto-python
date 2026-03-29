class Ente:
    """Ente es la interfaz de los elementos autonomos del laberinto."""
    def __init__(self):
        self.vidas = 50
        self.poder = 1
        self.posicion = None
        self.juego = None

    def atacar(self):
        enemigo = self.buscar_enemigo()
        if enemigo:
            enemigo.es_atacado_por(self)

    def es_atacado_por(self, alguien):
        self.vidas -= alguien.poder
        print(f"{self} es atacado por {alguien}. Vidas: {self.vidas}")

    def buscar_enemigo(self):
        raise NotImplementedError

class Personaje(Ente):
    """Personaje es el prota del juego."""
    def __init__(self, nombre):
        super().__init__()
        self.nombre = nombre

    def buscar_enemigo(self):
        pass # El personaje ataca de forma manual

    def __str__(self):
        return self.nombre

class Bicho(Ente):
    """Bicho representa a los enemigos del personaje."""
    def __init__(self, modo):
        super().__init__()
        self.modo = modo

    def actua(self):
        self.modo.actua(self)

    def buscar_enemigo(self):
        return self.juego.buscar_personaje(self)

    def __str__(self):
        return "Bicho-Malo"