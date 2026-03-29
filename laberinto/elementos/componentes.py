class ElementoMapa:
    """Componente (Patrón Composite). Interfaz común."""
    def entrar(self, alguien):
        raise NotImplementedError
    def es_bomba(self): return False
    def es_puerta(self): return False
    
    def recorrer(self, bloque):
        """Patrón Iterator (interno). 'bloque' es una función."""
        raise NotImplementedError

class Hoja(ElementoMapa):
    """(Patrón Composite). Elementos simples."""
    def recorrer(self, bloque):
        bloque(self)

class Contenedor(ElementoMapa):
    """Composite. Elemento con hijos."""
    def __init__(self):
        self.hijos = []
        self.norte = None
        self.sur = None
        self.este = None
        self.oeste = None

    def agregar_hijo(self, elemento):
        self.hijos.append(elemento)

    def recorrer(self, bloque):
        bloque(self)
        for hijo in self.hijos:
            hijo.recorrer(bloque)
        # Recorremos también las orientaciones si tienen elementos
        for orientacion in [self.norte, self.sur, self.este, self.oeste]:
            if orientacion:
                orientacion.recorrer(bloque)

class Laberinto(Contenedor):
    def agregar_habitacion(self, habitacion):
        self.agregar_hijo(habitacion)

    def entrar(self, alguien):
        print(f"{alguien} ha entrado en el laberinto")
        hab = self.obtener_habitacion(1)
        if hab: hab.entrar(alguien)

    def obtener_habitacion(self, num):
        for hijo in self.hijos:
            if getattr(hijo, 'num', None) == num:
                return hijo
        return None