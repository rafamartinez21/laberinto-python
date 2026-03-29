import time

class Modo:
    """Strategy: Interfaz de comportamiento."""
    def actua(self, bicho):
        # Esto es también un mini TEMPLATE METHOD
        self.camina(bicho)
        self.ataca(bicho)
        self.duerme(bicho)

    def ataca(self, bicho): 
        bicho.atacar()
        
    def camina(self, bicho): 
        pass # Simplificado para el ejemplo
        
    def duerme(self, bicho): 
        raise NotImplementedError

class Agresivo(Modo):
    def duerme(self, bicho):
        print(f"{bicho} duerme (modo agresivo)")
        time.sleep(1)

class Perezoso(Modo):
    def duerme(self, bicho):
        print(f"{bicho} duerme profundamente (modo perezoso)")
        time.sleep(3)