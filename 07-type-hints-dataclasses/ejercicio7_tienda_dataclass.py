from abc import ABC, abstractmethod
from dataclasses import dataclass, field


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


carrito = Carrito()
carrito.agregar(ProductoFisico("Zapatillas", 150.00, 1.5))
carrito.agregar(ProductoDigital("Curso Python", 49.90))

for p in carrito.productos.values():
    print(p)
print(f"Subtotal: S/ {carrito.subtotal():.2f}")
print(f"Descuento: S/ {carrito.descuento():.2f}")
print(f"Envío: S/ {carrito.envio():.2f}")
print(f"Total: S/ {carrito.total():.2f}")

metodos: list[MetodoPago] = [Tarjeta(), Yape(), Efectivo()]
for metodo in metodos:
    print(f"{metodo.nombre}: S/ {metodo.total_a_pagar(carrito.total()):.2f}")
