
# 📘 API de Gestión de productos y pedidos



---

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 2 Módulo 2 |
| Versión | 0.0.3 |
| Fecha de inicio | Miércoles 2, diciembre 2026 |
| Última actualización | 5 de diciembre 2026 |
| Estado | En desarrollo |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/berthagr/Modulo2MasterTarea2.git |

### 1.1. Descripción

El proyecto presenta una API desarrollada con FastAPI y Python. Permite registrar y administrar productos y pedidos en MySQL

### 1.2. Objetivos

- Diseñar e implementar una API REST con FastAPI para gestionar productos y pedidos.
- Conectar la API con MySQL mediante `mysql.connector` y variables de entorno.
- Validar los datos de entrada con modelos Pydantic.
- Separar la aplicación en routers, servicios y acceso a datos.


### 1.3. Alcance del proyecto

**Incluye:**

- Consulta, alta, actualización y eliminación de productos.
- Listado de pedidos con sus productos, consulta por id y agregado de productos a un pedido.
- Documentación de la API y consultas SQL de referencia con datos de prueba.

**No incluye:**

- Autenticación de usuarios.
- Gestión de pagos o facturación real.
- Modificación y eliminación de pedidos (pendiente).
- Despliegue en producción.

---

## 2. Requisitos del proyecto

### 2.1. Requisitos funcionales

| ID | Requisito | Estado |
|---|---|---|
| RF-01 | CRUD de gestión de productos | Listo |
| RF-02 | Base de datos MySQL | Listo (conexión y lectura de productos) |
| RF-03 | CRUD de gestión de pedidos | En proceso |

## 3. Tecnologías y herramientas

### 3.1. Stack tecnológico

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje del backend |
| FastAPI | Framework de la API REST |
| MySQL | Base de datos relacional |
| Pydantic | Validación de modelos de datos |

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

La aplicación sigue una arquitectura en capas. `main.py` crea la aplicación FastAPI y registra los routers. Cada router recibe la petición HTTP, valida el cuerpo con los modelos de `models/` y llama a su servicio. El servicio aplica las reglas de negocio (por ejemplo, responder 404 si el pedido no existe, o agrupar las filas del `JOIN` por pedido) y llama a la capa de base de datos. Esa capa ejecuta SQL parametrizado sobre MySQL, y las escrituras confirman los cambios con `commit()`. La conexión se lee de `.env` en `config/connections.py`.

### 4.2. Diagrama de arquitectura

```mermaid
flowchart TD
    Cliente[Cliente HTTP / Postman] --> Main[main.py: FastAPI]
    Main --> RP[routers/products.py]
    Main --> RO[routers/orders.py]
    RP --> SP[services/products.py]
    RO --> SO[services/orders.py]
    SP --> DP[database/database_products.py]
    SO --> DO[database/database_orders.py]
    DP --> DB[(MySQL: store-ph)]
    DO --> DB
    CFG[config/connections.py] -.-> DB

```

### 4.3. Estructura de directorios

```text
Modulo2MasterTarea2/
├── main.py                  # Crea FastAPI y registra los routers
├── routers/
│   ├── home.py              # Ruta raíz de la API
│   ├── products.py          # Endpoints de productos
│   └── orders.py            # Endpoints de pedidos
├── config/
│   └── connections.py       # Gestión de la conexión a MySQL
├── database/
│   ├── database_products.py # Consultas SQL a la tabla products
│   └── database_orders.py   # Consultas SQL a orders y order_products
├── models/
│   ├── product.py           # Modelos Product y ProductCreate 
│   └── order.py             # Modelos Order, ProductToAdd y AddProductsToOrder 
├── services/
│   ├── products.py          # Lógica de productos entre router y base de datos
│   └── orders.py            # Lógica de pedidos (agrupa filas, valida existencia)
├── tests/
│   └── queries.sql          # Consultas SQL de referencia y datos de prueba
├── docker-compose.yml       # Contenedor de MySQL
├── venv/                    # Entorno virtual de Python
├── .env                     # Variables privadas de conexión (no se sube a git)
├── .env.example             # Plantilla de .env sin valores reales
├── .vscode/settings.json    # Configuración del editor
└── .gitignore
└── README.md                # Documentación del proyecto
```

### 4.4. Descripción de módulos

| Módulo | Responsabilidad | Descripción |
|---|---|---|
| `main.py` | Inicialización de la API | Crea la aplicación FastAPI y registra los routers. |
| `routers/home.py` | Ruta de inicio | Define el endpoint raíz (`GET /`). |
| `config/connections.py` | Conexión con la base de datos | Carga las variables de entorno y crea la conexión reutilizable mediante `mysql.connector`. |
| `routers/products.py` | Endpoints de productos | Define `GET /products`, `GET /product/{id}`, `POST /products`, `PUT /product/{id}` y `DELETE /product/{id}`. |
| `routers/orders.py` | Endpoints de pedidos | Define `GET /orders`, `GET /order/{id}` y `POST /order/{id}`. |
| `services/products.py` | Lógica de productos | Recibe la conexión del router y llama a `database/database_products.py`. |
| `services/orders.py` | Lógica de pedidos | Agrupa las filas del `JOIN` por pedido, responde 404 si el pedido no existe y llama a `database/database_orders.py`. |
| `database/database_products.py` | Acceso a datos de productos | Consultas `SELECT`, `INSERT`, `UPDATE` y `DELETE` sobre `products`. Las escrituras hacen `commit()`. |
| `database/database_orders.py` | Acceso a datos de pedidos | Consultas sobre `orders` y `order_products`, incluida la inserción de productos en un pedido. |
| `models/product.py` | Validación de productos | `Product` (con `id`) y `ProductCreate` (sin `id`, para crear y actualizar), con reglas de longitud, rango y precio (`Decimal`). |
| `models/order.py` | Validación de pedidos | `Order`, `ProductToAdd` (`id_product`, `units` mayor que 0) y `AddProductsToOrder` (lista no vacía). |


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
cd Modulo2MasterTarea1

# Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
venv/bin/pip install fastapi "uvicorn[standard]" mysql-connector-python python-dotenv pydantic twitchAPI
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


La base de datos `store-ph` debe contener la tabla `products` con las columnas `id`, `name`, `description`, `units`, `stock` y `price`, que usa `GET /products`.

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

---

## 6. Implementación y desarrollo

### 6.1. Funcionalidades implementadas

| ID | Funcionalidad | Descripción | Estado |
|---|---|---|---|
| F-01 | Ruta de inicio | Página HTML de bienvenida en `GET /` | Listo |
| F-02 | Conexión a MySQL | Lectura de `.env` y conexión reutilizable con `mysql.connector` | Listo |
| F-03 | Listar productos | `GET /products` consulta la tabla `products` y devuelve JSON | Listo |
| F-04 | Productos (otras operaciones) | `GET /product/{id}`, `POST`, `PUT` y `DELETE` de productos. `POST` y `PUT` validan el body con `ProductCreate` | Implementado (pruebas en vivo de `POST` y `DELETE` pendientes; ver 8.3) |
| F-05 | Pedidos | `GET /orders`, `GET /order/{id}` y `POST /order/{id}` (agregar productos con unidades) | Implementado (`PUT` y `DELETE` de pedidos pendientes) |

### 6.2. Descripción de los componentes principales

- **`main.py`:** crea la aplicación `app` y registra los routers de inicio, productos y pedidos.
- **`config/connections.py`:** clase `DatabaseConnection`. Lee `.env`, valida las variables requeridas y crea la conexión con `mysql.connector` solo la primera vez.
- **`routers/products.py`:** `GET /products`, `GET /product/{id}`, `POST /products` (body `ProductCreate`), `PUT /product/{id}` (body `ProductCreate`) y `DELETE /product/{id}`.
- **`routers/orders.py`:** `GET /orders`, `GET /order/{id}` y `POST /order/{id}`. El body de `POST` se valida con `AddProductsToOrder`.
- **`services/products.py`:** llama a la capa de datos de productos y devuelve el resultado al router.
- **`services/orders.py`:** valida que el pedido exista, agrupa las filas del `JOIN` por pedido y arma la respuesta de `POST /order/{id}`.
- **`database/database_products.py`:** consultas `SELECT`, `INSERT`, `UPDATE` y `DELETE` sobre `products`.
- **`database/database_orders.py`:** consultas sobre `orders` y `order_products`, incluida la inserción de productos en un pedido.
- **`models/product.py`:** `Product` (con `id`) y `ProductCreate` (sin `id`).
- **`models/order.py`:** `Order`, `ProductToAdd` y `AddProductsToOrder`.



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
| POST | `/order/{id}` | Agrega productos a un pedido; si ya estaba, suma las unidades (404 si el pedido no existe) | `id` (int, ruta), cuerpo JSON `{"products": [{"id_product": int, "units": int}]}` con `units` mayor que 0 |
| POST | `/orders` | Pendiente | Cuerpo JSON `Order` |
| PUT | `/order/{id}` | Pendiente | — |
| DELETE | `/order/{id}` | Pendiente | — |

**NOTA IMPORTANTE:** Los endpoints `POST /orders`, `PUT /order/{id}` y `DELETE /order/{id}` están comentados en `routers/orders.py` y no están disponibles. 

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
**NOTA IMPORTANTE:** `order_products` tiene claves foráneas a `orders` y `products`. Por eso, borrar un producto que está en un pedido falla (ver 8.3). 
---

## 7. Pruebas y validación

### 7.1. Estrategia de pruebas

Las pruebas se hicieron de forma manual, con `curl` y el navegador, contra el servidor de desarrollo. Para cada cambio se comprobó que el módulo importa, que las rutas responden con el código esperado y, cuando fue posible, que los datos quedan guardados en MySQL. Las escrituras se probaron con una base de datos simulada o con ids que no existen, para no modificar datos reales. No hay suite automatizada todavía.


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

---

## 8. Observaciones y decisiones técnicas

### 8.1. Observaciones generales

- La API arranca y conecta con MySQL después de corregir el parámetro de tipo `DatabaseConnection` en el endpoint `POST /products`, que impedía importar `main.py`.
- Los datos de prueba de productos y pedidos están en `tests/queries.sql`. En la última consulta de pedidos, solo el pedido 1 tenía productos: los pedidos 2 a 10 no tenían filas en `order_products`.
- Las respuestas de error usan los códigos HTTP estándar: 404 para recursos inexistentes y 422 para cuerpos inválidos.

### 8.2. Decisiones técnicas

| Fecha | Decisión | Justificación | Impacto |
|---|---|---|---|
| 2026-12-05 | Separar router, servicio y base de datos por entidad | Cada capa tiene una responsabilidad: el router recibe la petición HTTP, el servicio aplica reglas y la base de datos solo consulta | Código más fácil de probar y de depurar |
| 2026-12-05 | Usar `ProductCreate` (sin `id`) para crear y actualizar productos | `Product` exige `id`, que un producto nuevo no tiene. El body se valida antes de llegar a la base de datos | Un body incompleto responde 422 sin llegar a MySQL |
| 2026-12-05 | Agrupar las filas del `JOIN` de pedidos en Python | El listado devuelve una fila por producto. Agruparlas en el servicio mantiene la base de datos sin lógica | `GET /orders` y `GET /order/{id}` devuelven cada pedido con su lista `products` |
| 2026-12-05 | Confirmar cada escritura con `commit()` en la conexión | Sin `commit()` el cambio puede no guardarse | Inserciones, actualizaciones y borrados de productos y pedidos |

### 8.3. Problemas y limitaciones

- **Credenciales:** `.env` tenía `DB_PASS=123` para el usuario `mysql`, pero la contraseña de ese usuario es `admin`. Esto producía un 500 en `/products` (error 1045). Se corrigió en `.env` y la plantilla `.env.example` ya usa el valor de `docker-compose.yml`. **(CORREGIDO)**
- **Recarga de `.env`:** `uvicorn --reload` solo recarga al cambiar archivos `.py`. Después de editar `.env` hay que reiniciar el servidor. **(CORREGIDO)**
- **Endpoints pendientes:** `POST /orders`, `PUT /order/{id}` y `DELETE /order/{id}` siguen sin implementar. **(CORREGIDO en actualización 0.0.3)**
- **Borrar productos usados en pedidos:** `order_products` tiene una clave foránea a `products`, así que `DELETE /product/{id}` falla con error 500 si el producto está en algún pedido. Falta decidir si se responde 409 o si se borran antes esas filas. **(CORREGIDO)**
- **Pruebas en vivo pendientes:** el `POST` y el `DELETE` de productos con datos reales no se han probado de punta a punta. Las pruebas hechas fueron con una base de datos simulada y con respuestas 404 y 422.**(ACTUALIZADO YA FUNCIONA)**


### 8.4. Aspectos pendientes

- Implementar `POST /orders`, `PUT /order/{id}` y `DELETE /order/{id}`.
- Decidir cómo manejar el borrado de productos que están en pedidos (responder 409 o borrar antes las filas de `order_products`). **(IMPORTANTE ANALIZAR)**
- Agregar pruebas automatizadas para servicios y rutas.

---

## 9. Mejoras y trabajo futuro

| ID | Mejora propuesta | Prioridad | Complejidad | Estado |
|---|---|---|---|---|
| M-01 | Implementar `POST /orders`, `PUT` y `DELETE` de pedidos | Alta | Media | Pendiente |
| M-02 | Manejar el borrado de productos que están en pedidos (409 o borrado en cascada) | Alta | Media | Pendiente |
| M-03 | Agregar pruebas automatizadas con pytest y una base de datos de prueba | Media | Media | Pendiente |
| M-04 | Agregar autenticación a las operaciones de escritura | Media | Alta | Pendiente |
| M-05 | Devolver mensajes de error claros cuando falle MySQL | Media | Baja | Pendiente |


### 9.1. Recomendaciones

- Ejecutar `tests/queries.sql` sobre una base limpia antes de probar, para tener datos consistentes.
- Reiniciar uvicorn después de cambiar la base de datos o `.env`, porque `--reload` no recarga esos cambios, cuando se deje de usar el debbugger.

---

## 10. Conclusiones

### 10.1. Resultados obtenidos

- La API lista, consulta, crea, actualiza y elimina productos en MySQL. Las rutas de pedidos listan pedidos con sus productos, consultan un pedido por id y agregan productos con unidades.
- Las validaciones con Pydantic y las comprobaciones de existencia responden 422 y 404 antes de tocar la base de datos cuando el caso lo requiere.



### 10.2. Valoración técnica

La separación en routers, servicios y acceso a datos permitió localizar los errores por capa, por ejemplo el nombre de función que no coincidía entre el router y el servicio. Validar el cuerpo con modelos Pydantic evita que datos incompletos lleguen a MySQL.


### 10.3. Dificultades encontradas

- Nombres de funciones que no coincidían entre el router y el servicio, lo que devolvía 500.
- Escrituras sin `commit()`, que impedían guardar los cambios.
- Servidores que no cargaban cambios recientes porque se iniciaron antes de editar el código.



### 10.4. Conclusión final

La API cumple el objetivo de gestionar productos y pedidos con MySQL. Quedan pendientes la modificación y eliminación de pedidos, el manejo de productos que están en pedidos y las pruebas automatizadas.


---

## 11. Control de versiones y cambios

| Versión | Fecha | Autor | Descripción de los cambios |
|---|---|---|---|
| 0.0.1 | 2026-12-05 | Bertha I. Garrastacho Reyes | Routers, modelos, servicio y acceso a BD para productos (`GET /products`) y estructura de pedidos. Plantilla `.env.example`. Corrección de credenciales de MySQL. Reglas de `.gitignore` para datos de Docker, claves y archivos de macOS/JetBrains. |
| 0.0.3 | 2026-12-05 | Bertha I. Garrastacho Reyes | Endpoints de productos (`GET /product/{id}`, `POST`, `PUT` y `DELETE`) con modelo `ProductCreate`. Endpoints de pedidos (`GET /orders`, `GET /order/{id}`, `POST /order/{id}`). Separación de `database_products.py` y `database_orders.py`. Consultas de referencia y datos de prueba en `tests/queries.sql`. Configuración de depuración en `.vscode/launch.json`. |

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
- Escribir las consultas SQL de productos y pedidos (`INSERT`, `UPDATE`, `DELETE`, consultas de listado y de pedido por id) y los datos de prueba de `tests/queries.sql`.
- Analizar problemas y errores del código (errores 500, 405 y 422, fallos de importación, falta de `commit()` y nombres de funciones que no coincidían entre capas), proponer correcciones.


**Límites de la verificación:**

- Las pruebas se hicieron con `curl` y con una base de datos simulada, no con una suite automatizada.
- `tests/queries.sql` no se ejecutó completo sobre una base limpia.
- El `POST`, `PUT` y `DELETE` de productos con datos reales no se han verificado de punta a punta (ver sección 7.2).


**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.
---

**Última actualización:** 5 de diciembre 2026
