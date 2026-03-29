from .componentes import Hoja

class Decorator(Hoja):
    def __init__(self, componente_decorado=None):
        self.componente = componente_decorado

class Bomba(Decorator):
    def __init__(self):
        super().__init__()
        self.activa = False

    def activar(self):
        self.activa = True
        print("Bomba activada")

    def desactivar(self):
        self.activa = False
        print("Bomba desactivada")

    def es_bomba(self): 
        return True