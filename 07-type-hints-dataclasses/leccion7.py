# =============================================================
# LECCIÓN 7: Type hints y dataclasses
# Ejecuta: python leccion7.py
# Es la base de FastAPI: ahí defines tus datos exactamente así.
# =============================================================
from dataclasses import dataclass, field
# dataclasses = módulo incluido en Python.
#   dataclass -> decorador que escribe __init__ y más por ti.
#   field     -> para configurar un atributo (ej: que empiece como lista vacía).


# --- 1. TYPE HINTS: indicar el TIPO de cada dato ---------------
# Se escriben con ":" después del nombre.
nombre: str = "Polo"
precio: float = 25.90
cantidad: int = 3
disponible: bool = True

# En funciones: tipo de cada parámetro y, con "->", tipo que devuelve.
def calcular_total(precio: float, cantidad: int) -> float:
    return precio * cantidad

print(calcular_total(25.90, 3))    # 77.69999999999999
# Los float no siempre son exactos en la computadora (es normal en todos
# los lenguajes). Por eso al mostrar montos usas :.2f -> 77.70

# Colecciones: el tipo de lo que va ADENTRO, entre corchetes.
nombres: list[str] = ["Polo", "Gorra"]          # lista de textos
carrito: dict[str, float] = {"Polo": 25.90}    # clave str -> valor float

# "X | None" = puede ser X o puede ser None (nada).
def buscar(nombre: str) -> float | None:
    return carrito.get(nombre)       # .get devuelve None si no existe

print(buscar("Medias"))              # None

# IMPORTANTE: Python NO bloquea si pones otro tipo. Los hints son
# una AYUDA: VS Code te avisa con subrayado, y el código se entiende
# mejor. FastAPI sí los usa para VALIDAR los datos que llegan.


# --- 2. DATACLASS: clases de datos sin escribir __init__ --------
# Antes escribías esto:
#   class Producto:
#       def __init__(self, nombre, precio):
#           self.nombre = nombre
#           self.precio = precio
# Con @dataclass, solo declaras los atributos con su tipo:

@dataclass                           # @ = decorador (lección 6)
class Producto:
    nombre: str
    precio: float
    stock: int = 0                   # valor por defecto (va DESPUÉS de los que no tienen)

    def costo_envio(self) -> float:  # los métodos se escriben igual que siempre
        return 0


polo = Producto("Polo", 25.90)       # __init__ creado automáticamente
print(polo)                          # Producto(nombre='Polo', precio=25.9, stock=0)
print(polo.precio)                   # 25.9
print(polo == Producto("Polo", 25.90))   # True -> compara por sus datos
# @dataclass crea solo: __init__, __repr__ (cómo se imprime) y __eq__ (comparar con ==).
# Si defines tu propio __str__, print() usa el tuyo.


# --- 3. ATRIBUTO QUE EMPIEZA COMO LISTA O DICCIONARIO VACÍO ----
@dataclass
class Carrito:
    productos: dict[str, Producto] = field(default_factory=dict)
    # field(default_factory=dict) = "cada carrito nuevo arranca con SU propio {}".
    # NO escribas  productos: dict = {}  -> da error en dataclass,
    # porque todos los carritos compartirían el mismo diccionario.

    def agregar(self, producto: Producto) -> bool:
        if producto.nombre in self.productos:
            return False
        self.productos[producto.nombre] = producto
        return True

    def subtotal(self) -> float:
        return sum(p.precio for p in self.productos.values())


c = Carrito()
c.agregar(polo)
print(f"Subtotal: S/ {c.subtotal():.2f}")   # S/ 25.90


# --- 4. HERENCIA CON DATACLASS ---------------------------------
@dataclass
class ProductoFisico(Producto):      # hereda nombre, precio y stock
    peso_kg: float = 1.0             # nuevo atributo: necesita valor por defecto
                                     # porque el padre ya tiene uno con default (stock)
    def costo_envio(self) -> float:
        return 5 + self.peso_kg * 2


zapatillas = ProductoFisico("Zapatillas", 150.00, stock=5, peso_kg=1.5)
print(zapatillas)                    # ProductoFisico(nombre='Zapatillas', ... peso_kg=1.5)
print(zapatillas.costo_envio())      # 8.0
# No hace falta super().__init__: dataclass arma el __init__ con todos los campos.


# --- 5. ARGUMENTOS POR POSICIÓN vs POR NOMBRE ------------------
# POR POSICIÓN: Python asigna los valores en el ORDEN de los atributos.
mochila1 = ProductoFisico("Mochila", 80.00, 3, 0.8)
#                          nombre   precio  stock peso_kg
# Problema: al leer "3, 0.8" no sabes cuál es el stock y cuál el peso.
# Si te equivocas de orden, Python NO avisa: guarda los datos cruzados.

# POR NOMBRE (nombre=valor): dices a qué atributo va cada valor.
mochila2 = ProductoFisico("Mochila", 80.00, stock=3, peso_kg=0.8)
mochila3 = ProductoFisico("Mochila", 80.00, peso_kg=0.8, stock=3)  # el orden no importa
mochila4 = ProductoFisico("Mochila", 80.00, peso_kg=0.8)           # stock usa su default (0)
print(mochila4.stock)                # 0

# Regla al mezclar: primero los de posición, después los de nombre.
#   ProductoFisico("Mochila", 80.00, stock=3)          -> bien
#   ProductoFisico(nombre="Mochila", 80.00)            -> SyntaxError
# Ya lo usaste antes: enumerate(precios, start=1), json.dump(..., indent=4)
# Úsalo cuando haya varios datos que se puedan confundir.


# --- 6. ¿POR QUÉ IMPORTA PARA FASTAPI? -------------------------
# En FastAPI definirás tus datos casi igual (con Pydantic):
#   class Producto(BaseModel):
#       nombre: str
#       precio: float
# Y si alguien envía precio="abc", FastAPI responde con un error
# automático. Los type hints que aprendes hoy hacen esa validación.


# =============================================================
# BUENAS PRÁCTICAS
# =============================================================
# - Pon type hints en parámetros y retornos de tus funciones.
# - Usa @dataclass para clases que son sobre todo DATOS (Producto).
# - Listas/diccionarios por defecto SIEMPRE con field(default_factory=...).
# - Atributos con valor por defecto van al final.
# - Usa nombre=valor al crear objetos con muchos datos: se lee mejor.

# =============================================================
# ERRORES COMUNES
# =============================================================
# - Creer que los type hints bloquean tipos incorrectos: Python no lo hace.
# - productos: dict = {}  en una dataclass -> ValueError: mutable default.
# - Poner un atributo SIN default después de uno CON default -> TypeError.
# - Olvidar el @dataclass: la clase no tendrá __init__ automático.