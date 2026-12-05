from fastapi import FastAPI
from config.connections import DatabaseConnection
from routers.home import router as home_router
from routers.products import router as product_router
from routers.orders import router as order_router

app = FastAPI(
    title="API de Gestion de Productos y Pedidos",
    version="0.0.1",
)

myphBD = DatabaseConnection()

app.include_router(home_router)
app.include_router(product_router)
app.include_router(order_router)

