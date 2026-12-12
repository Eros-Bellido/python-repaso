# =============================================================
# LECCIÓN 8: Guardar y cargar OBJETOS en JSON + limpiar el input
# Lo que necesitas para el mini proyecto final.
# Ejecuta: python leccion8.py
# =============================================================
import json
import os
from dataclasses import dataclass, asdict
# asdict = función de dataclasses que convierte un objeto dataclass
#          en un diccionario normal (para poder guardarlo en JSON).


@dataclass
class Producto:
    nombre: str
    precio: float


@dataclass
class ProductoFisico(Producto):
    peso_kg: float


# --- 1. EL PROBLEMA: json NO sabe guardar objetos ---------------
polo = Producto("Polo", 25.90)
# json.dumps(polo)  -> TypeError: Object of type Producto is not JSON serializable
# json solo entiende: dict, list, str, int, float, bool y None.
# (json.dumps = como json.dump, pero devuelve el texto en vez de escribir un archivo)


# --- 2. OBJETO -> DICCIONARIO con asdict -------------------------
print(asdict(polo))                  # {'nombre': 'Polo', 'precio': 25.9}

# Problema: al guardar, se pierde QUÉ TIPO de producto era.
# Solución: agregar una clave "tipo" a mano.
zapatillas = ProductoFisico("Zapatillas", 150.0, 1.5)
datos = asdict(zapatillas)
datos["tipo"] = "fisico"
print(datos)   # {'nombre': 'Zapatillas', 'precio': 150.0, 'peso_kg': 1.5, 'tipo': 'fisico'}

# type(obj).__name__ (lección 6) también sirve: "ProductoFisico"


# --- 3. DICCIONARIO -> OBJETO: reconstruir según el "tipo" -------
def crear_producto(datos: dict) -> Producto:
    if datos["tipo"] == "fisico":
        return ProductoFisico(datos["nombre"], datos["precio"], datos["peso_kg"])
    return Producto(datos["nombre"], datos["precio"])

reconstruido = crear_producto(datos)
print(reconstruido)                  # ProductoFisico(nombre='Zapatillas', ...)
print(reconstruido.peso_kg)          # 1.5 -> volvió a ser un objeto de verdad


# --- 4. GUARDAR VARIOS: una LISTA de diccionarios ---------------
productos = [polo, zapatillas]
lista = []
for p in productos:
    d = asdict(p)
    d["tipo"] = "fisico" if isinstance(p, ProductoFisico) else "simple"
    lista.append(d)
# "A if condición else B" = if en una línea: vale A si se cumple, si no B.

with open("demo.json", "w", encoding="utf-8") as archivo:
    json.dump(lista, archivo, indent=4, ensure_ascii=False)

with open("demo.json", "r", encoding="utf-8") as archivo:
    cargados = [crear_producto(d) for d in json.load(archivo)]
# [crear_producto(d) for d in ...] = list comprehension (lección 5):
# arma una lista nueva aplicando crear_producto a cada diccionario.
print(cargados)

os.remove("demo.json")               # limpiar el archivo de prueba


# --- 5. LIMPIAR LO QUE ESCRIBE EL USUARIO ------------------------
texto = "  FIN  "
print(texto.strip())                 # "FIN"   -> quita espacios al inicio y al final
print(texto.strip().lower())         # "fin"   -> todo a minúsculas
# Así "Fin", "FIN" y " fin " cuentan igual:
#   opcion = input("> ").strip().lower()
print("polo".capitalize())           # "Polo"  -> primera letra en mayúscula


# --- 6. MENÚ EN CONSOLA -----------------------------------------
# Patrón: while True + mostrar opciones + if/elif por cada opción.
#   while True:
#       print("1. Agregar  2. Ver  3. Salir")
#       opcion = input("Opción: ").strip()
#       if opcion == "1":
#           ...
#       elif opcion == "2":
#           ...
#       elif opcion == "3":
#           break
#       else:
#           print("Opción inválida")
# Ojo: input devuelve texto, por eso se compara con "1" (str), no con 1.


# =============================================================
# BUENAS PRÁCTICAS
# =============================================================
# - Guarda en JSON solo DATOS (diccionarios); los objetos se reconstruyen al cargar.
# - Guarda siempre el "tipo" si tienes varias clases hijas.
# - Una función para convertir a dict y otra para reconstruir (cada una, una tarea).
# - Limpia el input con .strip() y .lower() antes de comparar.

# =============================================================
# ERRORES COMUNES
# =============================================================
# - json.dump(objeto) directo -> TypeError: not JSON serializable.
# - Olvidar el "tipo": al cargar, todo vuelve como Producto simple.
# - Comparar input con un número: input() == 1 nunca es True.
# - KeyError al cargar si el JSON no tiene una clave (ej: falta "peso_kg").