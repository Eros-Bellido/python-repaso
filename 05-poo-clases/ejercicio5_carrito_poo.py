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

    def producto_mas_caro(self):
        mas_caro = None
        for p in self.productos.values():
            if mas_caro is None or p.precio > mas_caro.precio:
                mas_caro = p
                
        return mas_caro 

carrito = Carrito()

while True:
    nombre = input("Ingrese producto y 'fin' para terminar: ")
    if nombre == 'fin':
        break
    elif nombre in carrito.productos:
        print("Producto ya registrado")
        continue

    while True:
        try:
            precio = float(input("Ingrese precio: "))
            if precio <= 0:
                print("Precio invalido")
                continue
            break
        except ValueError:
            print("No es un dato valido, debe ser un numero, Ejemplo: 25.6")

    producto = Producto(nombre, precio)
    carrito.agregar(producto)

if carrito.esta_vacio():
    print("Carrito vacío")

else:
    for p in carrito.productos.values():
        print(p)
    
    print(f"Hay {len(carrito.productos)} productos en el carrito")

    print(f"Producto más caro: {carrito.producto_mas_caro()}")

    print(f"Subtotal: S/ {carrito.subtotal():.2f}")
    print(f"Descuento: S/ {carrito.descuento():.2f}")
    print(f"Total: S/ {carrito.total():.2f}")
