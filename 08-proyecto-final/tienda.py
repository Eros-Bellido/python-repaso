from abc import ABC, abstractmethod
from dataclasses import dataclass, field, asdict
import json


@dataclass
class Producto:
    nombre: str
    precio: float

    def costo_envio(self) -> float:
        return 0

    def __str__(self) -> str:
        return f"{self.nombre} - S/ {self.precio:.2f}"

 
@dataclass   
class ProductoFisico(Producto):
    peso_kg: float

    def costo_envio(self) -> float:
        return 5 + self.peso_kg * 2

    def __str__(self) -> str:
        return f"{super().__str__()} ({self.peso_kg} kg)"


@dataclass
class ProductoDigital(Producto):
    pass


@dataclass
class Carrito:
    productos: dict[str, Producto] = field(default_factory=dict)

    def agregar(self, producto: Producto) -> bool:
        if producto.nombre in self.productos:
            return False
        self.productos[producto.nombre] = producto
        return True

    def subtotal(self) -> float:
        return sum(p.precio for p in self.productos.values())

    def descuento(self) -> float:
        sub = self.subtotal()
        if sub > 200:
            return sub * 0.15
        elif sub > 100:
            return sub * 0.10
        else:
            return 0

    def total(self) -> float:
        return self.subtotal() - self.descuento() + self.envio()

    def esta_vacio(self) -> bool:
        return len(self.productos) == 0

    def producto_mas_caro(self) -> Producto | None:
        mas_caro = None
        for p in self.productos.values():
            if mas_caro is None or p.precio > mas_caro.precio:
                mas_caro = p
        return mas_caro

    def envio(self) -> float:
        return sum(p.costo_envio() for p in self.productos.values())


class MetodoPago(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    @abstractmethod
    def comision(self, monto: float) -> float:
        pass

    def total_a_pagar(self, monto: float) -> float:
        return monto + self.comision(monto)


class Tarjeta(MetodoPago):
    def __init__(self) -> None:
        super().__init__("Tarjeta")

    def comision(self, monto: float) -> float:
        return monto * 0.03


class Yape(MetodoPago):
    def __init__(self) -> None:
        super().__init__("Yape")

    def comision(self, monto: float) -> float:
        return 0


class Efectivo(MetodoPago):
    def __init__(self) -> None:
        super().__init__("Efectivo")

    def comision(self, monto: float) -> float:
        return 0


def mostrar_carrito(carrito: Carrito) -> None:
    if carrito.esta_vacio():
        print("Carrito vacío")
        return 
    
    for p in carrito.productos.values():
        print(p)
    print(f"Hay {len(carrito.productos)} productos")
    print(f"El producto más caro: {carrito.producto_mas_caro()}")
    print(f"Subtotal: S/ {carrito.subtotal():.2f}")
    print(f"Descuento: S/ {carrito.descuento():.2f}")
    print(f"Envío: S/ {carrito.envio():.2f}")
    print(f"Total: S/ {carrito.total():.2f}")


def pedir_numero(mensaje: str) -> float:
    while True:
        try:
            numero = float(input(mensaje))
            if numero > 0:
                return numero
            else:
                print("Debe ser mayor a 0")
                continue
        except ValueError:
            print("Dato invalido")


def agregar_producto(carrito: Carrito) -> None:
    while True:
        tipo = input("Ingrese Tipo 'f' (fisico) o 'd' (Digital): ").strip().lower()
        if tipo == "f" or tipo == "d":
            break
        print("Tipo no valido")

    nombre = input("Ingrese nombre del Producto: ").strip()
    if nombre in carrito.productos:
        print("Producto ya registrado")
        return 

    precio = pedir_numero("Ingrese precio: ")
    if tipo == "f":
        peso = pedir_numero("Ingrese peso: ")
        carrito.agregar(ProductoFisico(nombre, precio, peso))
    else:
        carrito.agregar(ProductoDigital(nombre, precio))

    print("Producto agregado")


def pagar(carrito: Carrito) -> None:
    if carrito.esta_vacio():
        print("\nNo hay nada que pagar")
        return

    print(f"Total: S/ {carrito.total():.2f}")

    metodos: list[MetodoPago] = [Tarjeta(), Yape(), Efectivo()]
    for i, metodo in enumerate(metodos, start=1):
        print(f"{i}. {metodo.nombre} - S/ {metodo.total_a_pagar(carrito.total()):.2f}")

    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= len(metodos):
                elegida = metodos[opcion - 1]
                monto = elegida.total_a_pagar(carrito.total())
                print(f"Pagaste S/ {monto:.2f} con {elegida.nombre}. ¡Gracias por su compra!")
                break
            print(f"Ingrese un numero entre 1 y {len(metodos)}")
        except ValueError:
            print("Dato invalido, ingrese un numero")
    carrito.productos.clear()


def crear_producto(dato: dict) -> Producto:
    if dato["tipo"] == "fisico":
        return ProductoFisico(dato["nombre"], dato["precio"], dato["peso_kg"])
    return ProductoDigital(dato["nombre"], dato["precio"])


def guardar_carrito(carrito: Carrito) -> None:
    lista = []
    for p in carrito.productos.values():
        d = asdict(p)
        d["tipo"] = "fisico" if isinstance(p, ProductoFisico) else "digital"
        lista.append(d)

    with open("carrito.json", "w", encoding="utf-8") as archivo:
        json.dump(lista, archivo, indent=4, ensure_ascii=False)


def cargar_carrito() -> Carrito:
    carrito = Carrito()
    try:
        with open("carrito.json", "r", encoding="utf-8") as archivo:
            for d in json.load(archivo):
                carrito.agregar(crear_producto(d))
        if not carrito.esta_vacio():
            print(f"\nCarrito recuperado con {len(carrito.productos)} productos.")
    except FileNotFoundError:
        pass
    return carrito


carrito = cargar_carrito()


while True:
    print("\n===MI TIENDA===")
    print("1. Agregar producto")
    print("2. Ver carrito")
    print("3. Pagar")
    print("4. Salir")
    opcion = input("Opcion: ").strip()

    if opcion == "1":
        agregar_producto(carrito)
    elif opcion == "2":
        mostrar_carrito(carrito)
    elif opcion == "3":
        pagar(carrito)
    elif opcion == "4":
        print("SALIR")
        guardar_carrito(carrito)
        break
    else:
        print("Opcion invalida")
