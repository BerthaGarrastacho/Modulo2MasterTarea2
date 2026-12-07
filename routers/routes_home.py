from fastapi import APIRouter, Depends
from fastapi.responses import HTMLResponse

from database.cache.cache_orders import LinkedList, OrdersLinkedList, get_cache_orders
from database.cache.cache_products import ProductsBSTreeTest

router = APIRouter(tags=["Home"])


@router.get("/test")
def get_test(llist: OrdersLinkedList = Depends(get_cache_orders)):
    return llist.pedidos

@router.get("/test2")
def get_test_lista():
    llist = LinkedList()
    # llist.addToPosition("A", 0)
    # llist.addToPosition("B", 1)
    # llist.addToPosition("C", 2)
    # llist.addToPosition("D", 0)
    # # print(llist.head)
    # llist.addToPosition("E", 1)
    # # print(llist.head)
    # llist.addToPosition("F", 4)
    # print(llist.head)
    # llist.get_on_position(0)
    return llist.get_on_position(0)
    # return llist

@router.get("/test3")
def get_test_tree():
    arbol = ProductsBSTreeTest()
    arbol.addToTree(9)
    arbol.addToTree(5)
    arbol.addToTree(10)
    arbol.addToTree(4)
    # arbol.addToTree(7)
    # arbol.addToTree(2)
    # arbol.addToTree(6)
    # arbol.addToTree(8)
    # arbol.addToTree(1)
    # arbol.addToTree(3)
    
    return arbol.search_node(10)


@router.get("/")
def get_home():
    return HTMLResponse(
        """
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Aplicacion FastAPI</title>
            <style>
                body {
                    min-height: 100vh;
                    margin: 0;
                    display: grid;
                    place-items: center;
                    background: #622133;
                    background: linear-gradient(54deg,rgba(98, 33, 51, 1) 0%, rgba(249, 213, 245, 1) 51%, rgba(98, 33, 51, 1) 100%);
                    font-family: Arial, sans-serif;
                }

                .card {
                    max-width: 500px;
                    margin: 20px;
                    padding: 32px;
                    border-radius: 16px;
                    background: white;
                    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
                    text-align: center;
                }

                .card h1 {
                    margin-top: 0;
                    color: #622133;
                }

                .card p {
                    color: #622133;
                }

                .card a {
                    display: inline-block;
                    margin-top: 12px;
                    padding: 10px 18px;
                    border-radius: 8px;
                    background: #622133;
                    color: white;
                    text-decoration: none;
                }

                .card a:hover {
                    background: #F9D5F5;
                    color: #622133;
                }
            </style>
        </head>
        <body>
            <div class="card">
                <h1>Modulo 2 - tarea 2</h1>
                <p>Bienvenido a la api desarrollada con FastAPI.</p>
                <a href="/docs">Abrir la Docs</a>
            </div>
        </body>
        </html>
        """
    )
