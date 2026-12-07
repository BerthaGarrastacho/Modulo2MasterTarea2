from fastapi import APIRouter, Depends

from database.cache.cache_products import ProductsBSTreeTest

router = APIRouter(tags=["TreeBS"])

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