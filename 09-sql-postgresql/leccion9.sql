-- =============================================================
-- LECCIÓN 9: SQL con PostgreSQL
-- Dónde se ejecuta: pgAdmin > clic derecho en la base "tienda" >
--   Query Tool. Pega este archivo, selecciona un bloque con el mouse
--   y presiona F5 (o el botón ▶) para ejecutar SOLO lo seleccionado.
-- "--" es un comentario en SQL (como "#" en Python).
-- Cada instrucción termina en punto y coma ;
-- Las palabras en MAYÚSCULA son de SQL (no es obligatorio, pero se lee mejor).
-- =============================================================


-- --- 0. LIMPIAR (permite volver a ejecutar todo desde cero) -----
-- DROP TABLE = borra una tabla. IF EXISTS = solo si existe (no da error).
-- Se borran en orden inverso porque unas dependen de otras.
DROP TABLE IF EXISTS pedido_items;
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS productos;
DROP TABLE IF EXISTS clientes;


-- --- 1. CREAR TABLAS: CREATE TABLE -------------------------------
-- Una tabla es como una lista de diccionarios con las MISMAS claves:
-- cada COLUMNA es un atributo, cada FILA es un registro.
CREATE TABLE productos (
    id       SERIAL PRIMARY KEY,                 -- número que se genera solo (1, 2, 3...)
    nombre   VARCHAR(100) NOT NULL UNIQUE,       -- texto de hasta 100 letras, obligatorio, sin repetir
    precio   NUMERIC(10, 2) NOT NULL CHECK (precio > 0),  -- decimal exacto: 10 dígitos, 2 decimales
    tipo     VARCHAR(10) NOT NULL CHECK (tipo IN ('fisico', 'digital')),
    peso_kg  NUMERIC(6, 2)                       -- puede quedar vacío (NULL) en los digitales
);
-- Tipos y reglas:
--   SERIAL         -> entero que se autoincrementa. Python: int
--   VARCHAR(n)     -> texto de máximo n caracteres. Python: str
--   NUMERIC(p, s)  -> decimal EXACTO (ideal para dinero). Python: float (o Decimal)
--   PRIMARY KEY    -> identifica cada fila; no se repite ni puede ser NULL
--   NOT NULL       -> el dato es obligatorio
--   UNIQUE         -> no se puede repetir (como tu validación de "Producto ya registrado")
--   CHECK (...)    -> regla que debe cumplirse (como tu pedir_numero: precio > 0)
--   NULL           -> "sin valor" (equivale a None en Python)

CREATE TABLE clientes (
    id      SERIAL PRIMARY KEY,
    nombre  VARCHAR(100) NOT NULL,
    email   VARCHAR(150) NOT NULL UNIQUE
);

CREATE TABLE pedidos (
    id          SERIAL PRIMARY KEY,
    cliente_id  INTEGER NOT NULL REFERENCES clientes(id),   -- FOREIGN KEY
    metodo_pago VARCHAR(20) NOT NULL,
    fecha       DATE NOT NULL DEFAULT CURRENT_DATE           -- si no la mandas, pone la de hoy
);
-- REFERENCES clientes(id) = CLAVE FORÁNEA (foreign key):
--   cliente_id debe existir en la tabla clientes. Así se RELACIONAN tablas.
--   Si intentas un pedido con cliente_id = 99 y no existe -> error.
-- DEFAULT = valor por defecto (como stock: int = 0 en tu dataclass).

CREATE TABLE pedido_items (
    pedido_id    INTEGER NOT NULL REFERENCES pedidos(id),
    producto_id  INTEGER NOT NULL REFERENCES productos(id),
    cantidad     INTEGER NOT NULL CHECK (cantidad > 0),
    PRIMARY KEY (pedido_id, producto_id)    -- clave de DOS columnas: un producto una vez por pedido
);
-- ¿Por qué una tabla aparte? Un pedido tiene MUCHOS productos y un producto
-- está en MUCHOS pedidos (relación "muchos a muchos"). Esta tabla los une.


-- --- 2. INSERTAR DATOS: INSERT INTO ------------------------------
-- Textos con comillas SIMPLES 'así'. Las dobles "así" son para nombres de columnas.
INSERT INTO productos (nombre, precio, tipo, peso_kg) VALUES
    ('Zapatillas', 150.00, 'fisico', 1.5),
    ('Polo', 25.90, 'fisico', 0.3),
    ('Mochila', 80.00, 'fisico', 0.8),
    ('Curso Python', 49.90, 'digital', NULL),
    ('Ebook SQL', 19.90, 'digital', NULL);
-- No mandas el id: SERIAL lo genera (1, 2, 3, 4, 5).

INSERT INTO clientes (nombre, email) VALUES
    ('Eros', 'eros@correo.com'),
    ('Ana', 'ana@correo.com'),
    ('Luis', 'luis@correo.com');

INSERT INTO pedidos (cliente_id, metodo_pago) VALUES
    (1, 'Yape'),       -- pedido 1 de Eros
    (2, 'Tarjeta'),    -- pedido 2 de Ana
    (1, 'Efectivo');   -- pedido 3 de Eros

INSERT INTO pedido_items (pedido_id, producto_id, cantidad) VALUES
    (1, 1, 1),   -- pedido 1: 1 Zapatillas
    (1, 4, 1),   -- pedido 1: 1 Curso Python
    (2, 2, 3),   -- pedido 2: 3 Polos
    (2, 5, 1),   -- pedido 2: 1 Ebook SQL
    (3, 3, 1);   -- pedido 3: 1 Mochila


-- --- 3. CONSULTAR: SELECT ... FROM -------------------------------
SELECT * FROM productos;                 -- * = todas las columnas
SELECT nombre, precio FROM productos;    -- solo algunas columnas


-- --- 4. FILTRAR: WHERE -------------------------------------------
SELECT nombre, precio FROM productos WHERE precio > 40;
SELECT nombre FROM productos WHERE tipo = 'digital';         -- = compara (no ==)
SELECT nombre FROM productos WHERE tipo = 'fisico' AND precio < 100;
SELECT nombre FROM productos WHERE peso_kg IS NULL;          -- NULL se pregunta con IS, no con =
SELECT nombre FROM productos WHERE nombre ILIKE '%py%';      -- contiene "py" sin importar mayúsculas
-- % = "cualquier texto". ILIKE ignora mayúsculas; LIKE las respeta.


-- --- 5. ORDENAR Y LIMITAR: ORDER BY, LIMIT ----------------------
SELECT nombre, precio FROM productos ORDER BY precio DESC;   -- DESC = mayor a menor
SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 1;  -- el más caro
-- ASC (por defecto) = menor a mayor.


-- --- 6. MODIFICAR Y BORRAR: UPDATE, DELETE -----------------------
UPDATE productos SET precio = 27.90 WHERE nombre = 'Polo';
-- ¡CUIDADO! UPDATE o DELETE SIN WHERE afecta TODAS las filas.
-- DELETE FROM productos WHERE id = 99;   (ejemplo: borra solo el producto 99)


-- --- 7. FUNCIONES DE AGREGACIÓN: COUNT, SUM, AVG, MAX, MIN -------
-- Calculan UN resultado a partir de muchas filas (como sum() y max() en Python).
SELECT COUNT(*) AS total_productos FROM productos;
SELECT AVG(precio) AS precio_promedio, MAX(precio) AS mas_caro FROM productos;
-- AS = alias: le pone un nombre a la columna del resultado.
SELECT ROUND(AVG(precio), 2) AS promedio FROM productos;    -- ROUND = redondear a 2 decimales


-- --- 8. AGRUPAR: GROUP BY ----------------------------------------
-- Junta las filas que tienen el mismo valor y aplica la función a cada grupo.
SELECT tipo, COUNT(*) AS cantidad, ROUND(AVG(precio), 2) AS promedio
FROM productos
GROUP BY tipo;
-- Resultado: una fila por tipo (fisico, digital).
-- Regla: lo que está en SELECT y NO es función (tipo) debe ir en GROUP BY.

-- HAVING = WHERE pero para GRUPOS (se aplica después de agrupar).
SELECT tipo, COUNT(*) AS cantidad FROM productos GROUP BY tipo HAVING COUNT(*) >= 3;


-- --- 9. UNIR TABLAS: JOIN ----------------------------------------
-- Junta filas de dos tablas donde se cumple una condición (normalmente la foreign key).
-- p y c son alias de tabla: escribir "p.id" en vez de "pedidos.id".
SELECT p.id AS pedido, c.nombre AS cliente, p.metodo_pago, p.fecha
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id;

-- Detalle de cada pedido: 3 tablas unidas
SELECT p.id AS pedido, c.nombre AS cliente, pr.nombre AS producto,
       i.cantidad, pr.precio, i.cantidad * pr.precio AS importe
FROM pedidos p
JOIN clientes c      ON c.id = p.cliente_id
JOIN pedido_items i  ON i.pedido_id = p.id
JOIN productos pr    ON pr.id = i.producto_id
ORDER BY p.id;

-- JOIN + GROUP BY: total gastado por cada cliente
SELECT c.nombre, COUNT(DISTINCT p.id) AS pedidos,
       SUM(i.cantidad * pr.precio) AS total_gastado
FROM clientes c
JOIN pedidos p       ON p.cliente_id = c.id
JOIN pedido_items i  ON i.pedido_id = p.id
JOIN productos pr    ON pr.id = i.producto_id
GROUP BY c.nombre
ORDER BY total_gastado DESC;
-- COUNT(DISTINCT p.id) = cuenta pedidos SIN repetir.
-- Luis no aparece: JOIN solo muestra filas que tienen pareja en la otra tabla.

-- LEFT JOIN = muestra TODAS las filas de la tabla de la izquierda,
-- aunque no tengan pareja (las columnas sin pareja salen NULL).
SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.nombre;
-- Ahora Luis sí aparece, con 0 pedidos.


-- =============================================================
-- BUENAS PRÁCTICAS
-- =============================================================
-- - Siempre una PRIMARY KEY por tabla (id).
-- - Usa NUMERIC para dinero, no FLOAT (FLOAT redondea mal, como viste en Python).
-- - Las reglas (NOT NULL, UNIQUE, CHECK) protegen los datos aunque el código falle.
-- - Relaciona tablas con FOREIGN KEY (REFERENCES), no repitiendo datos.
-- - Antes de un UPDATE o DELETE, prueba el mismo WHERE con un SELECT.
-- - Usa alias (AS) para que los resultados se entiendan.

-- =============================================================
-- ERRORES COMUNES
-- =============================================================
-- - UPDATE / DELETE sin WHERE -> modifica o borra TODA la tabla.
-- - Comillas dobles para textos: WHERE nombre = "Polo" -> error. Usa 'Polo'.
-- - WHERE peso_kg = NULL -> nunca encuentra nada. Usa IS NULL.
-- - Olvidar el ; entre instrucciones.
-- - En GROUP BY, poner en SELECT una columna que no está agrupada -> error.
-- - Insertar un pedido con un cliente_id que no existe -> error de foreign key.