from fastapi import FastAPI
from routers.routes_home import router as home_router
from routers.routes_products import router as product_router
from routers.routes_orders import router as order_router
from routers.routes_linked_list import router as linked_list_router
from routers.routes_treebst import router as routes_treebst_router

app = FastAPI(
    title="API de Gestion de Productos y Pedidos",
    version="0.0.4",
)

app.include_router(home_router)
app.include_router(product_router)
app.include_router(order_router)
app.include_router(linked_list_router)
app.include_router(routes_treebst_router)

