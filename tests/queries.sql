-- ------------------------------------------------------------
-- PRODUCTS
-- ------------------------------------------------------------

-- Listar todos los productos
SELECT p.id, p.name, p.description, p.units, p.stock, p.price
FROM products p
ORDER BY p.id;

-- Obtener un producto por id
SELECT p.id, p.name, p.description, p.units, p.stock, p.price
FROM products p
WHERE p.id = %s;

-- ------------------------------------------------------------
-- ORDERS
-- ------------------------------------------------------------

-- Crear la tabla de pedidos
CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    client VARCHAR(500) NOT NULL,
    facturation_date DATETIME NOT NULL,
    payment_confirmed BOOLEAN NOT NULL DEFAULT FALSE,
    created_date DATETIME NULL
);

-- Si la tabla orders ya existe sin la columna created_date (la rellena POST /orders):
-- ALTER TABLE orders ADD COLUMN created_date DATETIME NULL;

-- Crear la tabla de relación pedido-producto
CREATE TABLE order_products (
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    units INT NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);


-- Obtener 10 pedidos con sus productos
-- La subconsulta toma los primeros 10 pedidos; el JOIN trae sus productos.
SELECT o.id, o.client, o.facturation_date, o.payment_confirmed,
       op.product_id, p.name, p.price, op.units
FROM (SELECT id FROM orders ORDER BY id LIMIT 10) AS t
JOIN orders o ON o.id = t.id
LEFT JOIN order_products op ON op.order_id = o.id
LEFT JOIN products p ON p.id = op.product_id
ORDER BY o.id, p.id;



-- Datos de prueba: 10 pedidos con 2 productos cada uno
-- Requiere que existan los productos con id 1 a 10 (tabla products).
INSERT INTO orders (id, client, facturation_date, payment_confirmed) VALUES
    (1,  'Ana López',        '2026-12-01 10:15:00', TRUE),
    (2,  'Carlos Méndez',    '2026-12-01 11:40:00', TRUE),
    (3,  'María Pérez',      '2026-12-02 09:05:00', FALSE),
    (4,  'Jorge Ramírez',    '2026-12-02 16:30:00', TRUE),
    (5,  'Lucía Torres',     '2026-12-03 12:00:00', TRUE),
    (6,  'Jorge Sánchez',    '2026-12-03 18:20:00', FALSE),
    (7,  'Sofía Herrera',    '2026-12-04 08:45:00', TRUE),
    (8,  'Diego Castillo',   '2026-12-04 13:10:00', TRUE),
    (9,  'Valeria Ruiz',     '2026-12-04 17:55:00', FALSE),
    (10, 'Andrés Morales',   '2026-12-05 10:00:00', TRUE);


-- ------------------------------------------------------------
-- PRODUCTS (operaciones de escritura)
-- ------------------------------------------------------------

-- Agregar un producto (id lo asigna AUTO_INCREMENT; en Python: cursor.lastrowid)
INSERT INTO products (name, description, units, stock, price)
VALUES (%s, %s, %s, %s, %s);

-- Actualizar los datos de un producto
UPDATE products
SET name = %s, description = %s, units = %s, stock = %s, price = %s
WHERE id = %s;

-- Eliminar un producto
-- Falla si el producto está en algún pedido (clave foránea de order_products).
DELETE FROM products WHERE id = %s;


-- ------------------------------------------------------------
-- ORDERS (consultas y operaciones nuevas)
-- ------------------------------------------------------------

-- Listar todos los pedidos con sus productos (una fila por producto)
SELECT o.id, o.client, o.facturation_date, o.payment_confirmed,
       op.product_id, p.name, p.price, op.units
FROM orders o
LEFT JOIN order_products op ON op.order_id = o.id
LEFT JOIN products p ON p.id = op.product_id
ORDER BY o.id, p.id;

-- Obtener un pedido por id con sus productos
SELECT o.id, o.client, o.facturation_date, o.payment_confirmed,
       op.product_id, p.name, p.price, op.units
FROM orders o
LEFT JOIN order_products op ON op.order_id = o.id
LEFT JOIN products p ON p.id = op.product_id
WHERE o.id = %s
ORDER BY p.id;

-- Comprobar que un pedido existe
SELECT 1 FROM orders WHERE id = %s;

-- Agregar productos a un pedido (si el producto ya estaba, suma las unidades)
INSERT INTO order_products (order_id, product_id, units)
VALUES (%s, %s, %s)
ON DUPLICATE KEY UPDATE units = units + VALUES(units);

-- Listado de pedidos en la forma anidada que devuelve GET /orders:
-- cada pedido con su lista "products" (la API lo arma en Python a partir
-- de las filas del listado de arriba; esta versión lo construye en MySQL).
-- Requiere MySQL 8 o superior (JSON_ARRAYAGG / JSON_OBJECT).
SELECT JSON_ARRAYAGG(
    JSON_OBJECT(
        'id', o.id,
        'client', o.client,
        'facturation_date', o.facturation_date,
        'payment_confirmed', o.payment_confirmed,
        'products', COALESCE((
            SELECT JSON_ARRAYAGG(
                JSON_OBJECT('id', p.id, 'name', p.name, 'price', p.price, 'units', op.units)
            )
            FROM order_products op
            JOIN products p ON p.id = op.product_id
            WHERE op.order_id = o.id
        ), JSON_ARRAY())
    )
) AS pedidos
FROM orders o
ORDER BY o.id;


-- ------------------------------------------------------------
-- PRODUCTS (datos de prueba)
-- ------------------------------------------------------------

-- Datos de prueba: 10 productos navideños (ids 1 a 10)
-- El producto "Elfo" (id 22) se creó con POST /products y no está incluido.
INSERT INTO products (id, name, description, units, stock, price) VALUES
    (1,  'Árbol de Navidad 1.8 m',          'Árbol artificial de pino con bisagras y base metálica plegable',                     1,  12,  149.90),
    (2,  'Luces LED para árbol',            'Guirnalda de 300 luces LED blancas cálidas con 8 modos de parpadeo',                1,  80,   24.99),
    (3,  'Esferas decorativas (set de 12)', 'Esferas navideñas de vidrio en rojo, dorado y blanco con acabado brillante',       12,  50,   18.50),
    (4,  'Corona de adviento',              'Corona de ramas de pino con velas LED y moños rojos de 35 cm',                      1,  30,   32.00),
    (5,  'Calcetines navideños (pack de 3)','Calcetines de algodón con diseños de renos, copos y muñecos de nieve',            3, 150,   14.90),
    (6,  'Chocolate artesanal navideño',    'Caja de 24 bombones de chocolate con relleno de menta y naranja',                  24,  60,   22.75),
    (7,  'Panettone clásico 900 g',         'Pan dulce italiano con frutas confitadas y almendras, horneado artesanalmente',     1,  40,   19.90),
    (8,  'Vino espumoso sin alcohol',       'Bebida espumosa de manzana y uva para brindis, botella de 750 ml',                  1,  75,   11.50),
    (9,  'Suéter navideño unisex',          'Suéter de punto con diseño de renos y tejido grueso, tallas S a XL',                1,  45,   39.90),
    (10, 'Caja de regalo premium',          'Caja rígida con tapa magnética, moño dorado e interior de papel decorativo',         1, 200,    8.75);


-- ------------------------------------------------------------
-- ORDERS (escritura de pedidos y de sus productos)
-- ------------------------------------------------------------

-- Crear un pedido vacío (POST /orders): sin productos y con payment_confirmed en falso.
-- En Python, las fechas son datetime.now() y el id sale de cursor.lastrowid.
INSERT INTO orders (client, created_date, facturation_date, payment_confirmed)
VALUES (%s, %s, %s, %s);

-- Actualizar un pedido (PUT /order/{id}): los parámetros en None conservan el valor actual.
-- La regla "payment_confirmed solo con al menos un producto" se valida antes, en el servicio.
UPDATE orders
SET client = COALESCE(%s, client),
    facturation_date = COALESCE(%s, facturation_date),
    payment_confirmed = COALESCE(%s, payment_confirmed)
WHERE id = %s;

-- Eliminar un pedido (DELETE /order/{id}): primero sus productos y después el pedido.
-- Se ejecutan en una transacción porque order_products tiene clave foránea a orders.
DELETE FROM order_products WHERE order_id = %s;
DELETE FROM orders WHERE id = %s;

-- Quitar productos de un pedido (DELETE /order/{id}/products): una ejecución por cada id.
-- Si el producto no está en el pedido, no borra nada y tampoco da error.
DELETE FROM order_products
WHERE order_id = %s AND product_id = %s;

-- Comprobar qué productos existen (antes de POST /order/add-products/{id}).
-- En Python se genera un %s por cada id de la lista; los demás ids no existen.
SELECT id FROM products WHERE id IN (%s, %s, %s);
