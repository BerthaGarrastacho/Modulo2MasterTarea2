
# 📘 API de Gestión de productos y pedidos



---

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 2 Módulo 2 |
| Versión | 0.0.4 |
| Fecha de inicio | Miércoles 2, diciembre 2026 |
| Última actualización | 6 de diciembre 2026 |
| Estado | En desarrollo |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/berthagr/Modulo2MasterTarea2.git |

### 1.1. Descripción

El proyecto presenta una API desarrollada con FastAPI y Python. Permite registrar y administrar productos y pedidos en MySQL. Un pedido se crea vacío, se le agregan o quitan productos, se actualiza (con la regla de confirmación de pago) y se elimina.

### 1.2. Objetivos

- Diseñar e implementar una API REST con FastAPI para gestionar productos y pedidos.
- Conectar la API con MySQL mediante `mysql.connector` y variables de entorno.
- Validar los datos de entrada con modelos Pydantic.
- Separar la aplicación en routers, servicios y acceso a datos.


### 1.3. Alcance del proyecto

**Incluye:**

- Consulta, alta, actualización y eliminación de productos.
- Alta, consulta (listado y por id), actualización y eliminación de pedidos.
- Agregar y quitar productos de un pedido, sumando las unidades si el producto ya estaba.
- Regla de negocio: un pedido solo puede marcarse como pagado (`payment_confirmed`) si tiene al menos un producto.
- Documentación de la API, configuración del depurador y consultas SQL de referencia con datos de prueba.

**No incluye:**

- Autenticación de usuarios.
- Gestión de pagos o facturación real.
- Despliegue en producción.

---

## 2. Requisitos del proyecto

### 2.1. Requisitos funcionales

| ID | Requisito | Estado |
|---|---|---|
| RF-01 | CRUD de gestión de productos | Listo |
| RF-02 | Base de datos MySQL | Listo |
| RF-03 | CRUD de gestión de pedidos, con alta y baja de sus productos | Listo |
| RF-04 | Un pedido solo puede confirmar el pago si tiene al menos un producto | Listo |

## 3. Tecnologías y herramientas

### 3.1. Stack tecnológico

| Tecnología | Utilización |
|---|---|
| Python 3.9 | Lenguaje del backend |
| FastAPI | Framework de la API REST |
| Uvicorn | Servidor ASGI que ejecuta la aplicación |
| MySQL | Base de datos relacional |
| mysql-connector-python | Conexión a MySQL |
| Pydantic | Validación de modelos de datos |
| Docker Compose | Contenedor de MySQL |

### 3.2. Herramientas utilizadas

- Editor de código: VSC
- Control de versiones: GIT - GITHUB
- Gestión de bases de datos: MySQL - dBeaver
- Testing: POSTMAN
- Despliegue: -
- Otras herramientas: CLAUDE

---

## 4. Arquitectura del proyecto

### 4.1. Descripción de la arquitectura

La aplicación sigue una arquitectura en capas. `main.py` crea la aplicación FastAPI y registra los routers. Cada router recibe la petición HTTP, valida el cuerpo con los modelos de `models/` y llama a su servicio. El servicio aplica las reglas de negocio (por ejemplo, responder 404 si el pedido no existe, 409 si se intenta confirmar el pago de un pedido sin productos, o agrupar las filas del `JOIN` por pedido) y llama a la capa de base de datos. Esa capa ejecuta SQL parametrizado sobre MySQL; las escrituras confirman los cambios con `commit()` sobre la conexión y, en los pedidos, deshacen con `rollback()` si algo falla. La conexión se lee de `.env` en `config/connections.py`.

### 4.2. Diagrama de arquitectura

```mermaid
flowchart TD
    Cliente[Cliente HTTP / Postman] --> Main[main.py: FastAPI]
    Main --> RH[routers/routes_home.py]
    Main --> RP[routers/routes_products.py]
    Main --> RO[routers/routes_orders.py]
    RP --> SP[services/services_products.py]
    RO --> SO[services/services_orders.py]
    SP --> DP[database/database_products.py]
    SO --> DO[database/database_orders.py]
    DP --> DB[(MySQL: store-ph)]
    DO --> DB
    CFG[config/connections.py] -.-> DB

```

### 4.3. Estructura de directorios

```text
Modulo2MasterTarea2/
├── main.py                    # Crea FastAPI y registra los routers
├── routers/
│   ├── routes_home.py         # Ruta raíz de la API
│   ├── routes_products.py     # Endpoints de productos
│   └── routes_orders.py       # Endpoints de pedidos
├── config/
│   └── connections.py         # Gestión de la conexión a MySQL
├── database/
│   ├── database_products.py   # Consultas SQL a la tabla products
│   └── database_orders.py     # Consultas SQL a orders y order_products
├── models/
│   ├── model_product.py       # Modelos Product y ProductCreate
│   └── model_order.py         # Modelos de pedidos (Order, OrderCreate, OrderUpdate, ...)
├── services/
│   ├── services_products.py   # Lógica de productos entre router y base de datos
│   └── services_orders.py     # Lógica de pedidos (agrupa filas, valida reglas)
├── tests/
│   └── queries.sql            # Consultas SQL de referencia y datos de prueba
├── .vscode/
│   ├── launch.json            # Configuración del depurador (uvicorn, puerto 5001)
│   └── settings.json          # Configuración del editor
├── docker-compose.yml         # Contenedor de MySQL
├── venv/                      # Entorno virtual de Python
├── .env                       # Variables privadas de conexión (no se sube a git)
├── .env.example               # Plantilla de .env sin valores reales
├── .gitignore
└── README.md                  # Documentación del proyecto
```

### 4.4. Descripción de módulos

| Módulo | Responsabilidad | Descripción |
|---|---|---|
| `main.py` | Inicialización de la API | Crea la aplicación FastAPI y registra los routers de inicio, productos y pedidos. |
| `routers/routes_home.py` | Ruta de inicio | Define el endpoint raíz (`GET /`), una página HTML con enlace a `/docs`. |
| `config/connections.py` | Conexión con la base de datos | Carga las variables de entorno y crea la conexión reutilizable mediante `mysql.connector`. |
| `routers/routes_products.py` | Endpoints de productos | Define `GET /products`, `GET /product/{id}`, `POST /products`, `PUT /product/{id}` y `DELETE /product/{id}`. |
| `routers/routes_orders.py` | Endpoints de pedidos | Define `GET /orders`, `GET /order/{id}`, `POST /orders`, `PUT /order/{id}`, `DELETE /order/{id}`, `POST /order/add-products/{id}` y `DELETE /order/{id}/products`. |
| `services/services_products.py` | Lógica de productos | Responde 404 si el producto no existe y llama a `database/database_products.py`. |
| `services/services_orders.py` | Lógica de pedidos | Agrupa las filas del `JOIN` por pedido, responde 404 si el pedido no existe, aplica la regla de `payment_confirmed` (409) y separa los productos eliminados de los no encontrados. |
| `database/database_products.py` | Acceso a datos de productos | Consultas `SELECT`, `INSERT`, `UPDATE` y `DELETE` sobre `products`, y la comprobación de qué ids de producto existen (`get_existing_product_ids`). Las escrituras hacen `commit()`. |
| `database/database_orders.py` | Acceso a datos de pedidos | Consultas sobre `orders` y `order_products`: listado, alta, actualización con `COALESCE`, borrado de un pedido (antes borra `order_products`), alta de productos con suma de unidades y baja de productos. Las escrituras hacen `commit()` y `rollback()` si fallan. |
| `models/model_product.py` | Validación de productos | `Product` (con `id`) y `ProductCreate` (sin `id`, para crear y actualizar), con reglas de longitud, rango y precio (`Decimal`). |
| `models/model_order.py` | Validación de pedidos | `Order` (pedido completo, hoy sin uso en las rutas), `OrderCreate` (`client`), `OrderUpdate` (campos opcionales), `ProductToAdd` (`id_product`, `units` mayor que 0), `AddProductsToOrder` (lista no vacía) y `ProductIdsToRemove` (lista de ids no vacía). |


---

## 5. Instalación y configuración

### 5.1. Requisitos previos

- Python 3.9 o una versión compatible.
- Entorno virtual de Python.
- MySQL Server o MySQL en ejecución.
- Cliente de MySQL, como dBeaver, MySQL Workbench o JetBrains DataGrip.
- Docker y Docker Compose, si se utiliza la configuración incluida para MySQL.
- Git para clonar y gestionar el repositorio.
- Postman o un navegador para probar `/docs` y las rutas de la API.

### 5.2. Instalación

```bash
# Clonar el repositorio
git clone https://github.com/berthagr/Modulo2MasterTarea2.git

# Acceder al directorio
cd Modulo2MasterTarea2

# Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
venv/bin/pip install fastapi "uvicorn[standard]" mysql-connector-python python-dotenv pydantic
```

### 5.2.1. Configuración de MySQL con Docker Compose

El proyecto incluye el archivo `docker-compose.yml`, que crea un contenedor MySQL mediante
Docker Compose:

```yaml
services:
  db:
    image: mysql:latest
    container_name: store-db
    restart: unless-stopped
    environment:
      MYSQL_ROOT_PASSWORD: 123
      MYSQL_DATABASE: store-ph
      MYSQL_USER: mysql
      MYSQL_PASSWORD: admin
    ports:
      - "3306:3306"
    volumes:
      - ./.db:/var/lib/mysql
```

Para iniciar el contenedor desde la raíz del proyecto:

```bash
docker compose up -d
```

Para comprobar que el contenedor está activo:

```bash
docker ps
```

Para detener los servicios:

```bash
docker compose down
```

Docker publica MySQL en el puerto local `3306`. Las variables de `.env` deben coincidir con
las credenciales definidas en `docker-compose.yml`. Si se utiliza el usuario `mysql`,
configurar:

```env
DB_HOST=127.0.0.1
DB_USER=mysql
DB_PASS=admin
DB_NAME=store-ph
DB_PORT=3306
```

### 5.3. Variables de entorno

Copiar la plantilla `.env.example` a `.env` en la raíz del proyecto y ajustar los valores:

```bash
cp .env.example .env
```

```env
DB_HOST=127.0.0.1
DB_USER=mysql
DB_PASS=admin
DB_NAME=store-ph
DB_PORT=3306
```

El archivo `.env` contiene credenciales reales y está en `.gitignore`, así que no se sube al repositorio.
Solo `.env.example` se versiona.

| Variable | Descripción | Obligatoria |
|---|---|---|
| `DB_HOST` | Dirección del servidor MySQL | Sí |
| `DB_USER` | Usuario de MySQL | Sí |
| `DB_PASS` | Contraseña del usuario MySQL | Sí |
| `DB_NAME` | Nombre de la base de datos, por ejemplo `store-ph` | Sí |
| `DB_PORT` | Puerto de MySQL. Con el `docker-compose.yml` del proyecto es `3306` | Sí |


La base de datos `store-ph` debe contener las tablas `products`, `orders` y `order_products` (ver 6.4). La tabla `orders` necesita además la columna `created_date`, que rellena `POST /orders`:

```sql
ALTER TABLE orders ADD COLUMN created_date DATETIME NULL;
```

### 5.4. Ejecución del servicio con uvicorn

La aplicación FastAPI está en el archivo `main.py`, en la variable `app`. Uvicorn es el servidor
que la ejecuta, así que el comando se escribe como `archivo:variable`, es decir, `main:app`.

**Antes de iniciar:**
1. Verificar que el contenedor de MySQL esté activo (`docker ps`).
2. Verificar que el archivo `.env` exista en la raíz del proyecto (sección 5.3).
3. Tener el entorno virtual activado, o usar la ruta `venv/bin/uvicorn` como en los ejemplos.

**Iniciar el servicio** desde la raíz del proyecto:

```bash
# Activar el entorno virtual (macOS / Linux)
source venv/bin/activate

# Levantar el servicio con recarga automática al guardar cambios
uvicorn main:app --reload --port 5001
```

Si no quieres activar el entorno, ejecuta el mismo comando con la ruta completa:

```bash
venv/bin/uvicorn main:app --reload --port 5001
```

En Windows, la ruta del ejecutable es `venv\Scripts\uvicorn`:

```bash
venv\Scripts\uvicorn main:app --reload --port 5001
```

**Opciones principales:**

| Opción | Descripción |
|---|---|
| `main:app` | Archivo `main.py` y objeto `app` que contiene la aplicación. |
| `--reload` | Reinicia el servicio automáticamente al cambiar código. Úsalo solo en desarrollo. |
| `--port 5001` | Puerto de escucha. Se usa `5001` porque en macOS el puerto `5000` lo ocupa AirDrop (sección 8.2). |
| `--host 127.0.0.1` | Dirección de escucha. Es el valor por defecto; usa `0.0.0.0` solo si necesitas acceder desde otro equipo. |

**Verificar que el servicio funciona:**

- Página principal: `http://127.0.0.1:5001/`
- Documentación interactiva (Swagger): `http://127.0.0.1:5001/docs`
- Lista de productos: `http://127.0.0.1:5001/products`

Para detener el servicio, presiona `Ctrl + C` en la terminal donde se está ejecutando.

**Problemas comunes al iniciar:**

| Síntoma | Causa probable | Solución |
|---|---|---|
| `500 Internal Server Error` en `/products` y en la terminal aparece `Access denied for user` (error 1045) | `DB_PASS` no coincide con la contraseña del usuario MySQL | Revisar `DB_USER` y `DB_PASS` en `.env` contra `docker-compose.yml` (usuario `mysql`, contraseña `admin`). |
| Sigue el error 500 después de corregir `.env` | El servidor se inició antes del cambio y conserva las variables anteriores | Detener uvicorn con `Ctrl + C` y volver a ejecutar el comando. `--reload` no recarga `.env`. |
| `Faltan variables en .env: ...` al iniciar | Falta alguna variable de conexión en `.env` | Completar las cinco variables de la sección 5.3 usando `.env.example` como base. |
| `Connection refused` o no conecta a MySQL | El contenedor no está activo | Ejecutar `docker ps` y, si hace falta, `docker compose up -d`. |
| `404 Not Found` o `405 Method Not Allowed` en una ruta que acabas de agregar o cambiar | El servidor se inició antes del cambio y conserva las rutas anteriores | Detener y volver a iniciar el servidor. Puedes comprobar las rutas cargadas en `/docs`. |
| `TypeError: unsupported operand type(s) for` y el nombre de un modelo | Se usó la sintaxis de unión con barra vertical (`X` o `None`), que requiere Python 3.10, y el entorno usa Python 3.9 | Usar `Optional[X]` de `typing`. |
| `ImportError: cannot import name ... from 'services'` | Se importó una función en vez del módulo | Importar el módulo: `from services import services_orders as order_service`. |
| `NameError: name 'List' is not defined` | Falta `from typing import List` | Agregar el import al archivo indicado en el traceback. |
| `Unknown column 'created_date' in 'field list'` (error 1054) en `POST /orders` | La tabla `orders` no tiene la columna `created_date` | Ejecutar el `ALTER TABLE` de la sección 5.3. |

### 5.5. Depuración con VS Code

`.vscode/launch.json` define la configuración **FastAPI (puerto 5001)**, que ejecuta `uvicorn main:app --port 5001` con `debugpy` y el Python del entorno virtual (`venv/bin/python`). Se inicia desde "Ejecutar y depurar" o con F5.

- Esta configuración no usa `--reload`: después de cambiar código o `.env` hay que detener y volver a iniciar la depuración. De lo contrario el servidor sigue con las rutas y modelos anteriores.
- `justMyCode` está en `false`, así que el depurador también entra en el código de las librerías.
- Un error de importación al iniciar impide que arranque todo el servidor. La terminal muestra el archivo y la línea.
- `python.terminal.useEnvFile` está activo en `.vscode/settings.json`.

---

## 6. Implementación y desarrollo

### 6.1. Funcionalidades implementadas

| ID | Funcionalidad | Descripción | Estado |
|---|---|---|---|
| F-01 | Ruta de inicio | Página HTML de bienvenida en `GET /` | Listo |
| F-02 | Conexión a MySQL | Lectura de `.env` y conexión reutilizable con `mysql.connector` | Listo |
| F-03 | Listar productos | `GET /products` consulta la tabla `products` y devuelve JSON | Listo |
| F-04 | Productos (otras operaciones) | `GET /product/{id}`, `POST`, `PUT` y `DELETE` de productos. `POST` y `PUT` validan el body con `ProductCreate` | Listo |
| F-05 | Consulta de pedidos | `GET /orders` y `GET /order/{id}` devuelven cada pedido con su lista `products` | Listo |
| F-06 | Crear pedido | `POST /orders` crea un pedido vacío con `payment_confirmed` en falso y fechas del servidor | Listo |
| F-07 | Productos de un pedido | `POST /order/add-products/{id}` comprueba que los productos existan y suma unidades; `DELETE /order/{id}/products` indica cuáles se eliminaron y cuáles no estaban | Listo |
| F-08 | Actualizar y eliminar pedidos | `PUT /order/{id}` con la regla de `payment_confirmed` y `DELETE /order/{id}` | Listo |
| F-09 | Depuración | Configuración de VS Code en `.vscode/launch.json` | Listo |

### 6.2. Descripción de los componentes principales

- **`main.py`:** crea la aplicación `app` y registra los routers de inicio, productos y pedidos.
- **`config/connections.py`:** clase `DatabaseConnection`. Lee `.env`, valida las variables requeridas y crea la conexión con `mysql.connector` solo la primera vez.
- **`routers/routes_products.py`:** `GET /products`, `GET /product/{id}`, `POST /products` (body `ProductCreate`), `PUT /product/{id}` (body `ProductCreate`) y `DELETE /product/{id}`.
- **`routers/routes_orders.py`:** `GET /orders`, `GET /order/{id}`, `POST /orders` (body `OrderCreate`), `PUT /order/{id}` (body `OrderUpdate`), `DELETE /order/{id}`, `POST /order/add-products/{id}` (body `AddProductsToOrder`) y `DELETE /order/{id}/products` (body `ProductIdsToRemove`).
- **`services/services_products.py`:** responde 404 si el producto no existe y llama a la capa de datos de productos.
- **`services/services_orders.py`:** valida que el pedido exista, agrupa las filas del `JOIN` por pedido, aplica la regla de `payment_confirmed` y separa los productos eliminados de los que no estaban en el pedido.
- **`database/database_products.py`:** consultas `SELECT`, `INSERT`, `UPDATE` y `DELETE` sobre `products`, y `get_existing_product_ids`, que indica cuáles de una lista de ids existen.
- **`database/database_orders.py`:** consultas sobre `orders` y `order_products`: listado, alta y actualización de pedidos, borrado de un pedido con sus productos, y alta (con suma de unidades) y baja de productos de un pedido.
- **`models/model_product.py`:** `Product` (con `id`) y `ProductCreate` (sin `id`).
- **`models/model_order.py`:** `Order`, `OrderCreate`, `OrderUpdate`, `ProductToAdd`, `AddProductsToOrder` y `ProductIdsToRemove`.



### 6.3. API y endpoints

| Método | Endpoint | Descripción | Parámetros |
|---|---|---|---|
| GET | `/` | Página de bienvenida (HTML) | — |
| GET | `/products` | Lista de productos desde MySQL | — |
| GET | `/product/{id}` | Devuelve un producto por id (404 si no existe) | `id` (int, ruta) |
| POST | `/products` | Crea un producto y devuelve el `id` asignado (201) | Cuerpo JSON `ProductCreate` (sin `id`) |
| PUT | `/product/{id}` | Actualiza un producto (404 si no existe) | `id` (int, ruta), cuerpo JSON `ProductCreate` |
| DELETE | `/product/{id}` | Elimina un producto y devuelve mensaje de éxito (404 si no existe) | `id` (int, ruta) |
| GET | `/orders` | Lista de pedidos con sus productos | — |
| GET | `/order/{id}` | Un pedido con sus productos (404 si no existe) | `id` (int, ruta) |
| POST | `/orders` | Crea un pedido vacío (sin productos), con `payment_confirmed` en falso y las fechas del servidor. Responde 201 con `{"message": "Nueva orden creada", "id": <pedido creado>}` | Cuerpo JSON `{"client": str}` (`OrderCreate`) |
| PUT | `/order/{id}` | Actualiza los campos enviados. 404 si el pedido no existe; 409 si se confirma el pago de un pedido sin productos. Responde `{"message": "Pedido actualizado correctamente"}` | `id` (int, ruta), cuerpo JSON `OrderUpdate`: `client`, `facturation_date`, `payment_confirmed` (todos opcionales) |
| DELETE | `/order/{id}` | Elimina el pedido y sus productos (404 si no existe). Responde `{"message": "Pedido eliminado correctamente"}` | `id` (int, ruta) |
| POST | `/order/add-products/{id}` | Agrega productos a un pedido; si ya estaba, suma las unidades. 404 si el pedido no existe o si algún `id_product` no existe en `products` (en ese caso no se inserta ninguno) | `id` (int, ruta), cuerpo JSON `{"products": [{"id_product": int, "units": int}]}` con `units` mayor que 0 |
| DELETE | `/order/{id}/products` | Quita productos de un pedido y devuelve `eliminados` y `no_encontrados` (404 si el pedido no existe) | `id` (int, ruta), cuerpo JSON `{"products": [int]}` con ids de producto |

**Reglas de negocio de los pedidos:**

- Un pedido nuevo no tiene productos y su `payment_confirmed` es falso. `created_date` y `facturation_date` se asignan con la hora del servidor.
- Al agregar productos a un pedido, todos los `id_product` deben existir en `products`; si falta alguno, la petición responde 404 con los ids que no existen y no se agrega ninguno.
- `payment_confirmed` solo puede ser verdadero si el pedido tiene al menos un producto (409 en caso contrario). La regla está en `services/services_orders.py`.
- Los nombres de las claves del body distinguen mayúsculas y las claves desconocidas se ignoran sin avisar.

### 6.4. Modelo de datos


| Tabla | Columna | Tipo sugerido | Restricción |
|---|---|---|---|
| `products` | `id` | INT | PK, AUTO_INCREMENT |
| `products` | `name` | VARCHAR(500) | NOT NULL |
| `products` | `description` | VARCHAR(1000) | NOT NULL |
| `products` | `units` | INT | NOT NULL |
| `products` | `stock` | INT | NOT NULL |
| `products` | `price` | DECIMAL(10,2) | NOT NULL |
| `orders` | `id` | INT | PK, AUTO_INCREMENT |
| `orders` | `client` | VARCHAR(500) | NOT NULL |
| `orders` | `facturation_date` | DATETIME | NOT NULL |
| `orders` | `payment_confirmed` | BOOLEAN | NOT NULL, DEFAULT FALSE |
| `orders` | `created_date` | DATETIME | NULL (se agrega con `ALTER TABLE`) |
| `order_products` | `order_id` | INT | PK compuesta, FK a `orders.id` |
| `order_products` | `product_id` | INT | PK compuesta, FK a `products.id` |
| `order_products` | `units` | INT | NOT NULL |


```mermaid
erDiagram
    products {
        int id PK
        varchar name
        varchar description
        int units
        int stock
        decimal price
    }
    orders {
        int id PK
        varchar client
        datetime created_date
        datetime facturation_date
        boolean payment_confirmed
    }
    order_products {
        int order_id PK
        int product_id PK
        int units
    }
    orders ||--o{ order_products : contiene
    products ||--o{ order_products : aparece_en
   
```
**NOTA IMPORTANTE:** `order_products` tiene claves foráneas a `orders` y `products`. Por eso, borrar un producto que está en un pedido falla (ver 8.3) y, para borrar un pedido, primero se eliminan sus filas de `order_products`.

`tests/queries.sql` ya incluye `created_date` en el `CREATE TABLE orders`. En una base que ya existe sin esa columna se agrega con:

```sql
ALTER TABLE orders ADD COLUMN created_date DATETIME NULL;
```

---

## 7. Pruebas y validación

### 7.1. Estrategia de pruebas

Las pruebas se hicieron de forma manual, con Postman, `curl` y el navegador, contra el servidor de desarrollo (puerto 5001, y 5002 para servidores de prueba). Para cada cambio se comprobó que el módulo importa (`import main`), que las rutas responden con el código esperado y, cuando fue posible, que los datos quedan guardados en MySQL. Algunas escrituras se probaron con una base de datos simulada o con ids que no existen, para no modificar datos reales. No hay suite automatizada todavía. Los casos T-15 a T-19 corresponden a los endpoints de pedidos de la versión 0.0.4 y están definidos pero sin ejecutar de punta a punta.


### 7.2. Registro de pruebas

| ID | Prueba | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|
| T-01 | `GET /products` | 200 con la lista de productos | 200 con la lista de productos | Correcta |
| T-02 | `GET /orders` | 200 con pedidos y sus productos | 200 con pedidos y sus productos | Correcta |
| T-03 | `GET /order/1` | 200 con el pedido 1 y sus productos | 200 con sus productos | Correcta |
| T-04 | `GET /order/999` | 404 "Pedido no encontrado" | 404 "Pedido no encontrado" | Correcta |
| T-05 | `POST /order/1` con tres productos | 200 y filas nuevas en `order_products` | 200; `GET /orders` muestra los productos agregados | Correcta |
| T-06 | `POST /products` con body incompleto | 422 | 422 | Correcta |
| T-07 | `GET /product/16` después de borrarlo | 404 | 404 | Correcta |
| T-08 | `DELETE /product/999999` (id inexistente) | 404 | 404 en servidor de prueba (puerto 5002) | Correcta |
| T-09 | `PUT /product/999999` (id inexistente) | 404 | 404 en servidor de prueba (puerto 5002) | Correcta |
| T-10 | `PUT /product/21` con body incompleto | 422 | 422 en servidor de prueba (puerto 5002) | Correcta |
| T-11 | `DELETE /product/{id}` con id existente | 200 con mensaje de eliminado | Verificado en vivo | Correcta |
| T-12 | `POST /products` con body válido | 201 con el `id` asignado | Verificado en vivo | Correcta |
| T-13 | `PUT /product/{id}` con id existente y body válido | 200 con mensaje de actualizado | Verificado en vivo | Correcta |
| T-14 | `POST /order/add-products/{id}` repetido con el mismo producto | Las unidades se suman en cada envío | Las unidades aumentan en cada envío (observado por la autora) | Correcta |
| T-15 | `POST /orders` con `{"client": "..."}` | 201 con el pedido vacío y `payment_confirmed` en falso | Verificado en vivo | Correcta |
| T-16 | `PUT /order/{id}` con `payment_confirmed: true` en un pedido sin productos | 409 "No se puede confirmar un pedido sin productos" | Verificado en vivo | Correcta |
| T-17 | `PUT /order/{id}` con `client` y `facturation_date` | 200 "Pedido actualizado correctamente" | Verificado en vivo | Correcta |
| T-18 | `DELETE /order/{id}` con id existente y con id inexistente | 200 y se borran sus productos y el pedido; 404 si no existe | Verificado en vivo | Correcta |
| T-19 | `DELETE /order/{id}/products` con `{"products": [1, 8, 7]}` | `eliminados` con los ids que estaban y `no_encontrados` con los demás | Verificado en vivo | Correcta |
| T-20 | `POST /order/add-products/{id}` con un `id_product` que no existe junto a uno válido | 404 "Los productos [id] no existen" y no se agrega ninguno | Sin ejecutar | Pendiente |

---

## 8. Observaciones y decisiones técnicas

### 8.1. Observaciones generales

- La API arranca y conecta con MySQL después de corregir el parámetro de tipo `DatabaseConnection` en el endpoint `POST /products`, que impedía importar `main.py`.
- Los datos de prueba de productos y pedidos están en `tests/queries.sql`. En la última consulta de pedidos, solo el pedido 1 tenía productos: los pedidos 2 a 10 no tenían filas en `order_products`.
- Las respuestas de error usan los códigos HTTP estándar: 404 para recursos inexistentes, 409 para una regla de negocio incumplida y 422 para cuerpos inválidos.
- Los modelos usan `Optional[...]` en vez de la sintaxis `X | None` porque el entorno virtual usa Python 3.9.
- El modelo `Order` (pedido completo) ya no lo usa ninguna ruta: se conserva como referencia de la forma completa de un pedido.

### 8.2. Decisiones técnicas

| Fecha | Decisión | Justificación | Impacto |
|---|---|---|---|
| 2026-12-05 | Separar router, servicio y base de datos por entidad | Cada capa tiene una responsabilidad: el router recibe la petición HTTP, el servicio aplica reglas y la base de datos solo consulta | Código más fácil de probar y de depurar |
| 2026-12-05 | Usar `ProductCreate` (sin `id`) para crear y actualizar productos | `Product` exige `id`, que un producto nuevo no tiene. El body se valida antes de llegar a la base de datos | Un body incompleto responde 422 sin llegar a MySQL |
| 2026-12-05 | Agrupar las filas del `JOIN` de pedidos en Python | El listado devuelve una fila por producto. Agruparlas en el servicio mantiene la base de datos sin lógica | `GET /orders` y `GET /order/{id}` devuelven cada pedido con su lista `products` |
| 2026-12-05 | Confirmar cada escritura con `commit()` en la conexión | Sin `commit()` el cambio puede no guardarse | Inserciones, actualizaciones y borrados de productos y pedidos |
| 2026-12-06 | Crear los pedidos sin productos y con `payment_confirmed` en falso | Un pedido se arma después, con `POST /order/add-products/{id}`. Las fechas `created_date` y `facturation_date` las pone el servidor (`datetime.now()`) | `OrderCreate` solo pide `client` |
| 2026-12-06 | Validar la regla de `payment_confirmed` en el servicio | `payment_confirmed` solo puede ser verdadero si el pedido tiene al menos un producto. El servicio consulta el pedido antes de actualizar | `PUT /order/{id}` responde 409 si se intenta confirmar un pedido vacío |
| 2026-12-06 | Actualizar pedidos con `COALESCE` y un modelo con campos opcionales (`OrderUpdate`) | Permite enviar solo los campos que cambian | Los campos no enviados conservan su valor |
| 2026-12-06 | Sumar las unidades al agregar un producto que ya está en el pedido | Clave primaria `(order_id, product_id)` y `ON DUPLICATE KEY UPDATE units = units + VALUES(units)` | Cada `POST` repetido incrementa las unidades |
| 2026-12-06 | Borrar un pedido eliminando antes sus filas de `order_products` | La clave foránea impide borrar el pedido mientras tenga productos. Ambos `DELETE` van en una transacción | `DELETE /order/{id}` deja la base consistente |
| 2026-12-06 | Quitar productos de un pedido indicando cuáles se eliminaron y cuáles no estaban | Un id que no está en el pedido no es un error de MySQL, pero el cliente debe saberlo | `DELETE /order/{id}/products` devuelve `eliminados` y `no_encontrados` |
| 2026-12-06 | Comprobar en el servicio que los productos existan antes de agregarlos a un pedido | Sin la comprobación, MySQL rechaza el id inexistente por la clave foránea (error 1452) y la API respondía 500. Una sola consulta con `IN` valida toda la lista antes de insertar | `POST /order/add-products/{id}` responde 404 con los ids que no existen y no agrega ninguno |

### 8.3. Problemas y limitaciones

- **Credenciales:** `.env` tenía `DB_PASS=123` para el usuario `mysql`, pero la contraseña de ese usuario es `admin`. Esto producía un 500 en `/products` (error 1045). Se corrigió en `.env` y la plantilla `.env.example` ya usa el valor de `docker-compose.yml`. **(CORREGIDO)**
- **Recarga de `.env`:** `uvicorn --reload` solo recarga al cambiar archivos `.py`, y la configuración de depuración no usa `--reload`. Después de editar `.env` o el código hay que reiniciar el servidor. **(CORREGIDO)**
- **Endpoints de pedidos:** `POST /orders`, `PUT /order/{id}` y `DELETE /order/{id}` están implementados desde la versión 0.0.4, junto con `DELETE /order/{id}/products`. Falta probarlos en vivo. **(IMPLEMENTADO)**
- **`payment_confirmed` al quitar productos:** la regla se valida solo cuando se envía `payment_confirmed: true` en `PUT /order/{id}`. Si después se quitan todos los productos con `DELETE /order/{id}/products`, el pedido queda confirmado sin productos. **(IMPLEMENTADO)**
- **Columna `created_date`:** `POST /orders` la rellena. El `CREATE TABLE` de `tests/queries.sql` ya la incluye; una base creada antes de la versión 0.0.4 necesita el `ALTER TABLE` de la sección 5.3. **(CORREGIDO)**
- **Respuesta de `POST /orders`:** devuelve el pedido completo dentro del campo `id`, no solo el número. **(IMPLEMENTADO)**
- **Falta `rollback()` en `post_products_to_order`:** si MySQL falla a mitad del `executemany`, la conexión compartida puede quedar con filas sin confirmar que guardaría el siguiente `commit()`. Las demás funciones de pedidos sí lo hacen. **(PENDIENTE)**
- **Respuesta de `POST /order/add-products/{id}`:** muestra los productos enviados en esa petición, no el total acumulado en el pedido.
- **Claves del body:** los nombres distinguen mayúsculas (`facturation_date`, no `facturation_Date`) y Pydantic ignora sin avisar las claves desconocidas (por ejemplo `cliente` en vez de `client`). **(CORREGIDO)**
- **Pruebas en vivo de productos:** el `POST`, `PUT` y `DELETE` de productos ya se verificaron con datos reales (T-11 a T-13). **(IMPLEMENTADO)**


### 8.4. Aspectos pendientes

- Probar en vivo los endpoints de pedidos de la versión 0.0.4 (T-15 a T-19). **(IMPLEMENTADO)**
- Decidir cómo manejar el borrado de productos que están en pedidos (responder 409 o borrar antes las filas de `order_products`). **(IMPLEMENTADO)** Se usa la regla de que si los productos no se encuentran, se muestra un mensaje de que los productos a eliminar no existen y solo se eliminan los que si existen.
- Revalidar `payment_confirmed` al quitar productos de un pedido que ya estaba confirmado. **(IMPLEMENTADO)**
- Agregar `created_date` al `CREATE TABLE orders` de `tests/queries.sql`. **(IMPLEMENTADO)**
- Alinear la versión de `main.py` (`0.0.1`) con la del README. **(CORREGIDO)**
- Agregar pruebas automatizadas para servicios y rutas. **(PENDIENTE)**

---

## 9. Mejoras y trabajo futuro

| ID | Mejora propuesta | Prioridad | Complejidad | Estado |
|---|---|---|---|---|
| M-01 | Implementar `POST /orders`, `PUT` y `DELETE` de pedidos | Alta | Media | **(IMPLEMENTADO)** |
| M-02 | Manejar el borrado de productos que están en pedidos (409 o borrado en cascada) | Alta | Media | **(IMPLEMENTADO)** |
| M-03 | Agregar pruebas automatizadas con pytest y una base de datos de prueba | Media | Media | Pendiente |
| M-04 | Agregar autenticación a las operaciones de escritura | Media | Alta | Pendiente |
| M-05 | Devolver mensajes de error claros cuando falle MySQL | Media | Baja | Pendiente |
| M-06 | Revalidar `payment_confirmed` al quitar productos de un pedido ya confirmado | Media | Baja | **(IMPLEMENTADO)** |


### 9.1. Recomendaciones

- Ejecutar `tests/queries.sql` sobre una base limpia antes de probar, para tener datos consistentes.
- Reiniciar uvicorn después de cambiar la base de datos o `.env`, porque `--reload` no recarga esos cambios, cuando se deje de usar el debbugger.

---

## 10. Conclusiones

### 10.1. Resultados obtenidos

- La API lista, consulta, crea, actualiza y elimina productos en MySQL.
- Las rutas de pedidos listan y consultan pedidos con sus productos, crean pedidos vacíos, los actualizan y eliminan, y agregan o quitan productos.
- Las validaciones con Pydantic y las comprobaciones de existencia responden 422, 404 y 409 antes de tocar la base de datos cuando el caso lo requiere.



### 10.2. Valoración técnica

La separación en routers, servicios y acceso a datos permitió localizar los errores por capa, por ejemplo el nombre de función que no coincidía entre el router y el servicio. Validar el cuerpo con modelos Pydantic evita que datos incompletos lleguen a MySQL. Colocar la regla de `payment_confirmed` en el servicio mantiene la capa de datos sin lógica de negocio.


### 10.3. Dificultades encontradas

- Escrituras sin `commit()` (o con `commit()` y `rollback()` llamados sobre el cursor en vez de la conexión), que impedían guardar los cambios.
- Servidores que no cargaban cambios recientes porque se iniciaron antes de editar el código (404 o 405 en rutas nuevas).
- Sintaxis de tipos incompatible con Python 3.9 (`X | None`) y claves del body con distinto nombre o mayúsculas que el modelo, que producían errores 422.
- Valores `datetime` en una respuesta `JSONResponse`, que no se convierten a JSON sin `jsonable_encoder`.



### 10.4. Conclusión final

La API cumple el objetivo de gestionar productos y pedidos con MySQL: ambos tienen operaciones de alta, consulta, actualización y baja. Quedan pendientes la prueba en vivo de los endpoints de pedidos de la versión 0.0.4, el manejo de productos que están en pedidos, la revalidación de `payment_confirmed` al quitar productos y las pruebas automatizadas.


---

## 11. Control de versiones y cambios

| Versión | Fecha | Autor | Descripción de los cambios |
|---|---|---|---|
| 0.0.1 | 2026-12-05 | Bertha I. Garrastacho Reyes | Routers, modelos, servicio y acceso a BD para productos (`GET /products`) y estructura de pedidos. Plantilla `.env.example`. Corrección de credenciales de MySQL. Reglas de `.gitignore` para datos de Docker, claves y archivos de macOS/JetBrains. |
| 0.0.3 | 2026-12-05 | Bertha I. Garrastacho Reyes | Endpoints de productos (`GET /product/{id}`, `POST`, `PUT` y `DELETE`) con modelo `ProductCreate`. Endpoints de pedidos (`GET /orders`, `GET /order/{id}`, `POST /order/{id}`). Separación de `database_products.py` y `database_orders.py`. Consultas de referencia y datos de prueba en `tests/queries.sql`. Configuración de depuración en `.vscode/launch.json`. |
| 0.0.4 | 2026-12-06 | Bertha I. Garrastacho Reyes | Renombre de módulos con prefijos `model_`, `routes_` y `services_`. Pedidos: `POST /orders` (pedido vacío), `PUT /order/{id}` (con la regla de `payment_confirmed`), `DELETE /order/{id}` y `DELETE /order/{id}/products`; el alta de productos pasa a `POST /order/add-products/{id}` y comprueba que los productos existan. Columna `created_date` en `orders`. Compatibilidad con Python 3.9 (`Optional`). |

---

## 12. Referencias y recursos

- [Documentación oficial de FastAPI](https://fastapi.tiangolo.com/)
- [Documentación oficial de Pydantic](https://docs.pydantic.dev/)
- [Documentación oficial de MySQL Connector/Python](https://dev.mysql.com/doc/connector-python/en/)
- [Documentación oficial de Docker Compose](https://docs.docker.com/compose/)
- [Documentación oficial de python-dotenv](https://saurabh-kumar.com/python-dotenv/)
- [Documentación oficial de OpenAPI](https://swagger.io/specification/)

---

## 13. Declaración de uso de herramientas de IA

Este proyecto se desarrolló con apoyo de un asistente de IA (Claude, de Anthropic), utilizado desde Claude Code en la terminal.

**Para qué se utilizó:**

- Redactar y actualizar esta documentación, incluidas las tablas de endpoints, el modelo de datos y los problemas conocidos.
- Escribir las consultas SQL de productos y pedidos (`INSERT`, `PUT`, `UPDATE`, `DELETE`, consultas de listado y de pedido por id), los datos de prueba de `tests/queries.sql` y proponer y la regla de `payment_confirmed`.
- Analizar problemas y errores del código (errores 500, 404, 405 y 422, fallos de importación, falta de `commit()`, y nombres de funciones que no coincidían entre capas) y proponer correcciones.


**Límites de la verificación:**

- Las pruebas se hicieron con Postman, `curl` y con una base de datos simulada, no con una suite automatizada.
- `tests/queries.sql` no se ejecutó completo sobre una base limpia. Solo se us'o para almacenar las queries


**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.
---

**Última actualización:** 6 de diciembre 2026
