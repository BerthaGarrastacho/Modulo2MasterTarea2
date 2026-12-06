from fastapi import FastAPI
from routers.routes_home import router as home_router
from routers.routes_products import router as product_router
from routers.routes_orders import router as order_router

app = FastAPI(
    title="API de Gestion de Productos y Pedidos",
    version="0.0.1",
)

app.include_router(home_router)
app.include_router(product_router)
app.include_router(order_router)

