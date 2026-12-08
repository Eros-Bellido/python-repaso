from abc import ABC, abstractmethod


class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def costo_envio(self):
        return 0

    def __str__(self):
        return f"{self.nombre} - S/ {self.precio:.2f}"
 
    
class ProductoFisico(Producto):
    def __init__(self, nombre, precio, peso_kg):
        super().__init__(nombre, precio)
        self.peso_kg = peso_kg

    def costo_envio(self):
        return 5 + self.peso_kg * 2

    def __str__(self):
        return f"{super().__str__()} ({self.peso_kg} kg)"


class ProductoDigital(Producto):
    pass


class Carrito:
    def __init__(self):
        self.productos = {}

    def agregar(self, producto):
        if producto.nombre in self.productos:
            return False
        self.productos[producto.nombre] = producto
        return True

    def subtotal(self):
        return sum(p.precio for p in self.productos.values())

    def descuento(self):
        sub = self.subtotal()
        if sub > 200:
            return sub * 0.15
        elif sub > 100:
            return sub * 0.10
        else:
            return 0

    def total(self):
        return self.subtotal() - self.descuento() + self.envio()

    def esta_vacio(self):
        return len(self.productos) == 0

    def producto_mas_caro(self):
        mas_caro = None
        for p in self.productos.values():
            if mas_caro is None or p.precio > mas_caro.precio:
                mas_caro = p
        return mas_caro

    def envio(self):
        return sum(p.costo_envio() for p in self.productos.values())


class MetodoPago(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def comision(self, monto):
        pass

    def total_a_pagar(self, monto):
        return monto + self.comision(monto)


class Tarjeta(MetodoPago):
    def __init__(self):
        super().__init__("Tarjeta")

    def comision(self, monto):
        return monto * 0.03


class Yape(MetodoPago):
    def __init__(self):
        super().__init__("Yape")

    def comision(self, monto):
        return 0


class Efectivo(MetodoPago):
    def __init__(self):
        super().__init__("Efectivo")

    def comision(self, monto):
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

metodos = [Tarjeta(), Yape(), Efectivo()]
for metodo in metodos:
    print(f"{metodo.nombre}: S/ {metodo.total_a_pagar(carrito.total()):.2f}")

