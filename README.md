# Python Repaso

Repaso de los fundamentos de Python, desde lo básico hasta la Programación Orientada a Objetos, y de **SQL con PostgreSQL**, como base para el desarrollo backend con **FastAPI** y aplicaciones con **IA (LangChain / LangGraph)**.

Cada carpeta tiene una lección con ejemplos comentados y ejecutables (`leccionN.py` o `leccionN.sql`) y un ejercicio práctico. Los ejercicios construyen paso a paso un **carrito de compras** que evoluciona hasta convertirse en una tienda completa en consola.

---

## Contenido

| # | Carpeta | Temas | Ejercicio |
|---|---------|-------|-----------|
| 1 | `01-variables-condicionales` | Variables, tipos de datos, `input`, condicionales, f-strings | Compra con descuento |
| 2 | `02-listas-bucles` | Listas, tuplas, `for`, `while`, `range`, `enumerate` | Carrito con listas |
| 3 | `03-diccionarios-funciones` | Diccionarios, sets, funciones, `return`, alcance (scope) | Carrito con diccionario y funciones |
| 4 | `04-modulos-errores-json` | Módulos propios, entornos virtuales, `try/except`, archivos JSON | Carrito con validación y guardado |
| 5 | `05-poo-clases` | Clases, objetos, `self`, atributos y métodos, `__str__` | Carrito con clases `Producto` y `Carrito` |
| 6 | `06-herencia-abstractas` | Herencia, `super()`, polimorfismo, clases abstractas (`ABC`) | Tienda con tipos de producto y métodos de pago |
| 7 | `07-type-hints-dataclasses` | Type hints, `@dataclass`, `field`, argumentos por nombre | Tienda con dataclasses |
| 8 | `08-proyecto-final` | Guardar y cargar objetos en JSON, limpieza de input, menú en consola | **Tienda completa** |
| 9 | `09-sql-postgresql` | Tablas, claves primarias y foráneas, `INSERT`, `SELECT`, `WHERE`, `UPDATE`, `JOIN`, `LEFT JOIN`, `GROUP BY` | Consultas sobre la base de datos de una tienda |

---

## Proyecto final: tienda en consola

Aplicación de consola que simula el carrito de una tienda online.

**Funcionalidades:**
- Agregar productos **físicos** (con peso y costo de envío) o **digitales** (sin envío).
- Ver el carrito: detalle, producto más caro, subtotal, descuento, envío y total.
- Descuentos automáticos: 10 % desde S/ 100 y 15 % desde S/ 200.
- Pagar con **Tarjeta** (3 % de comisión), **Yape** o **Efectivo**.
- Validación de todos los datos ingresados (texto, números negativos, opciones inválidas, productos repetidos).
- El carrito se **guarda en `carrito.json`** al salir y se **recupera** al volver a abrir el programa.

**Conceptos aplicados:**
- POO: clases, herencia (`ProductoFisico`, `ProductoDigital`) y polimorfismo (cada producto calcula su propio envío).
- Clase abstracta `MetodoPago` que obliga a cada método de pago a definir su comisión.
- `@dataclass` y type hints en todo el código.
- Manejo de errores con `try/except`.
- Persistencia de datos en JSON (`asdict` + reconstrucción de objetos según su tipo).
- Código organizado en funciones con una sola responsabilidad.

---

## Cómo ejecutarlo

Requisitos: **Python 3.10 o superior** y Git.

```bash
git clone https://github.com/Eros-Bellido/python-repaso.git
cd python-repaso/08-proyecto-final
python tienda.py
```

Cualquier lección o ejercicio de Python se ejecuta igual, desde su carpeta:

```bash
cd 05-poo-clases
python leccion5.py
```

Para la parte de SQL (requiere PostgreSQL):
1. Crear una base de datos llamada `tienda`.
2. Ejecutar `09-sql-postgresql/leccion9.sql` (crea las tablas e inserta los datos de ejemplo).
3. Ejecutar las consultas de `09-sql-postgresql/ejercicio9.sql`.

---

## Tecnologías

- Python 3 (librería estándar: `dataclasses`, `abc`, `json`)
- PostgreSQL y pgAdmin 4
- Git y GitHub

---

## Autor

**Eros Bellido Mera**
Ingeniería de Sistemas — Universidad de Lima
[LinkedIn](https://www.linkedin.com/in/erosbellido/) · [GitHub](https://github.com/Eros-Bellido)