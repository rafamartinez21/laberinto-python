class Orientacion:
    _instancia = None
    
    @classmethod
    def default(cls):
        """Patrón Singleton."""
        if cls._instancia is None:
            cls._instancia = cls.__new__(cls)
        return cls._instancia

    def __init__(self):
        raise RuntimeError("Usa .default() en lugar de instanciar directamente")

class Norte(Orientacion): pass
class Sur(Orientacion): pass
class Este(Orientacion): pass
class Oeste(Orientacion): pass