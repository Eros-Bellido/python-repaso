# =============================================================
# LECCIÓN 6: POO 2 - Herencia, polimorfismo y clases abstractas
# Ejecuta: python leccion6.py
# =============================================================
from abc import ABC, abstractmethod
# abc = módulo de Python (viene incluido) para crear clases abstractas.
#   ABC            -> clase de la que heredas para que tu clase sea abstracta.
#   abstractmethod -> marca un método como OBLIGATORIO para las hijas.


# --- 1. HERENCIA: una clase "hija" reutiliza a la "padre" ------
# ProductoFisico ES UN Producto, pero con algo extra (el peso).
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def costo_envio(self):
        return 0

    def __str__(self):
        return f"{self.nombre} - S/ {self.precio:.2f}"


class ProductoFisico(Producto):              # (Producto) = hereda de Producto
    def __init__(self, nombre, precio, peso_kg):
        super().__init__(nombre, precio)     # reutiliza el __init__ del padre
        self.peso_kg = peso_kg               # y agrega lo suyo

    def costo_envio(self):                   # SOBRESCRIBE el método del padre
        return 5 + self.peso_kg * 2

    def __str__(self):
        return f"{super().__str__()} ({self.peso_kg} kg)"   # extiende el del padre


class ProductoDigital(Producto):
    pass                                     # hereda todo tal cual (envío = 0)
# pass = "no hago nada aquí". Python exige al menos una línea dentro
#   de una clase o función; pass sirve para dejarla vacía a propósito.

# super() = "la clase padre". super().__init__(...) ejecuta el __init__
#   de Producto, para no repetir self.nombre = ... y self.precio = ...


zapatillas = ProductoFisico("Zapatillas", 150.00, 1.5)
curso = ProductoDigital("Curso Python", 49.90)

print(zapatillas)                 # Zapatillas - S/ 150.00 (1.5 kg)
print(zapatillas.costo_envio())   # 8.0  -> versión de ProductoFisico
print(curso.costo_envio())        # 0    -> versión heredada de Producto
# isinstance(objeto, Clase) -> True/False: ¿este objeto es de esta clase?
print(isinstance(zapatillas, ProductoFisico))   # True
print(isinstance(zapatillas, Producto))         # True  -> una hija también ES su padre
print(isinstance(zapatillas, ProductoDigital))  # False
# Úsalo para VALIDAR datos. Para decidir comportamiento, usa polimorfismo.

# type(objeto).__name__ -> el nombre de su clase como texto
print(type(zapatillas).__name__)                # ProductoFisico


# --- 2. POLIMORFISMO: mismo método, distinto comportamiento ----
# Llamas igual a todos, y cada objeto responde a su manera.
productos = [zapatillas, curso]
envio_total = sum(p.costo_envio() for p in productos)
print(f"Envío total: S/ {envio_total:.2f}")   # S/ 8.00
# No preguntas "¿es físico o digital?": cada uno sabe su costo.


# --- 3. CLASE ABSTRACTA: un molde que NO se puede usar directo --
# Define QUÉ métodos deben tener las hijas, sin decir CÓMO.
class MetodoPago(ABC):                # hereda de ABC -> es abstracta
    @abstractmethod                   # @ = decorador: una "etiqueta" sobre el método
    def comision(self, monto):
        pass                          # sin implementación: cada hija la define

    def total_a_pagar(self, monto):   # método NORMAL: lo heredan todas
        return monto + self.comision(monto)


class Tarjeta(MetodoPago):
    def comision(self, monto):
        return monto * 0.03           # 3%


class Yape(MetodoPago):
    def comision(self, monto):
        return 0


print(f"Tarjeta: S/ {Tarjeta().total_a_pagar(100):.2f}")   # S/ 103.00
print(f"Yape:    S/ {Yape().total_a_pagar(100):.2f}")      # S/ 100.00

# MetodoPago()   -> TypeError: no se puede crear un objeto de una clase abstracta
# Si una hija NO implementa comision() -> tampoco se puede crear (TypeError)


# --- 4. CLASE ABSTRACTA vs INTERFAZ (pregunta de entrevista) ----
# Clase abstracta: puede tener métodos abstractos Y métodos ya
#   implementados (como total_a_pagar). Comparte código con sus hijas.
# Interfaz: SOLO define qué métodos deben existir, sin código.
#   Es un contrato puro. En Java/C# existe la palabra "interface".
#   En Python no existe: se imita con una ABC que solo tiene
#   métodos abstractos.
# Además, en Java una clase hereda de UNA sola clase pero puede
#   implementar VARIAS interfaces.
#
# Respuesta corta: "La clase abstracta es un molde parcial que comparte
#   código; la interfaz es un contrato que solo dice qué métodos
#   debe tener una clase, sin implementarlos."


# =============================================================
# BUENAS PRÁCTICAS
# =============================================================
# - Usa herencia solo si se cumple "ES UN": ProductoFisico ES UN Producto.
# - Usa super() para reutilizar el código del padre (DRY).
# - Aprovecha el polimorfismo: llama al mismo método en todos los
#   objetos en vez de llenar el código de if isinstance(...).
# - Usa clases abstractas para obligar a las hijas a tener ciertos métodos.

# =============================================================
# ERRORES COMUNES
# =============================================================
# - Olvidar super().__init__(...) -> la hija no tiene nombre ni precio.
# - Querer crear un objeto de una clase abstracta -> TypeError.
# - Escribir mal el nombre al sobrescribir (costo_enivo): Python no
#   avisa, simplemente usa el método del padre.
# - Olvidar el @abstractmethod: la clase deja de obligar a nada.