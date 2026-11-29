class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} - S/ {self.precio:.2f}"
    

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
        return self.subtotal() - self.descuento()

    def esta_vacio(self):
        return len(self.productos) == 0

