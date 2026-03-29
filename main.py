from laberinto.creacion.builder import LaberintoBuilder, Director

# 1. Inicializamos el patrón Builder
builder = LaberintoBuilder()
director = Director(builder)

# 2. El director construye el laberinto
print("--- CONSTRUYENDO EL LABERINTO ---")
juego = director.construir_laberinto_simple()

# 3. Metemos al personaje (equivalente al Playground de Smalltalk)
print("\n--- INICIANDO JUEGO ---")
juego.agregar_personaje("Pepe")

# 4. Probamos el iterador con las puertas
print("\n--- ABRIENDO PUERTAS ---")
juego.abrir_puertas()