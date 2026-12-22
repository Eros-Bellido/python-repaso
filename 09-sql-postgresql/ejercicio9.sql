-- =============================================================
-- EJERCICIO 9: Consultas SQL sobre la base "tienda"
-- Antes: ejecutar secciones 0, 1 y 2 de leccion9.sql (datos originales)
-- =============================================================

-- MAPA DE TABLAS
-- productos    (id, nombre, precio, tipo, peso_kg)
-- clientes     (id, nombre, email)
-- pedidos      (id, cliente_id, metodo_pago, fecha)
-- pedido_items (pedido_id, producto_id, cantidad)


-- --- PARTE A: CONSULTAS SIMPLES -------------------------------

-- 1. Productos físicos ordenados por peso, de mayor a menor (nombre y peso)
SELECT nombre, peso_kg FROM productos WHERE tipo = 'fisico' ORDER BY peso_kg DESC;

-- 2. Productos con precio entre 20 y 100, ordenados por precio
SELECT nombre, precio FROM productos WHERE 20 <= precio AND precio <= 100 ORDER BY precio;

-- 3. Por cada tipo de producto: cuántos hay y su precio más alto
SELECT tipo , COUNT(*) AS cantidad , MAX(precio) AS precio_maximo FROM productos GROUP BY tipo;


-- --- PARTE B: INSERTAR ----------------------------------------

-- 4. Clienta Sofia (sofia@correo.com), un pedido suyo pagado con Yape
--    y que ese pedido tenga 1 Curso Python
INSERT INTO clientes(nombre, email) VALUES ('Sofia' , 'sofia@correo.com');
INSERT INTO pedidos(cliente_id, metodo_pago) VALUES (4, 'Yape');
INSERT INTO pedido_items(pedido_id, producto_id, cantidad) VALUES (4,4,1);

-- --- PARTE C: JOIN --------------------------------------------

-- 5. Pedidos pagados con Yape, con el nombre del cliente
SELECT p.id AS pedido, c.nombre AS cliente 
FROM pedidos p JOIN clientes c ON c.id = p.cliente_id WHERE metodo_pago = 'Yape';

-- 6. Total de cada pedido: id del pedido, nombre del cliente y total
SELECT p.id AS pedido, c.nombre AS cliente, SUM(pr.precio * i.cantidad) AS total
FROM pedidos p JOIN clientes c ON c.id = p.cliente_id
JOIN pedido_items i ON p.id = i.pedido_id
JOIN productos pr ON pr.id = i.producto_id GROUP BY p.id, c.nombre ORDER BY p.id;

-- 7. Producto más vendido (según la suma de cantidades)
SELECT pr.nombre AS producto, SUM(i.cantidad) AS vendidos FROM 
productos pr JOIN pedido_items i ON pr.id = i.producto_id GROUP BY pr.nombre ORDER BY vendidos DESC LIMIT 1;  

-- 8. Clientes que no tienen ningún pedido
SELECT c.nombre FROM clientes c 
LEFT JOIN pedidos p ON c.id = p.cliente_id
WHERE p.id IS NULL;

-- --- PARTE D: ACTUALIZAR --------------------------------------

-- 9. Subir 10% el precio de los productos digitales
--    (primero probar el WHERE con un SELECT)
SELECT nombre, precio, tipo FROM productos WHERE tipo = 'digital';
UPDATE productos SET precio = precio*1.1 WHERE tipo = 'digital';
