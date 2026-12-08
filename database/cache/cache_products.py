
import random
from functools import lru_cache

from database.database_products import get_product_list
from models.model_product import Product

class NodeTree():
    def __init__(self, value, left = None, right = None):
        self.value = value    # dato que guarda el nodo
        self.left = left      # referencia al siguiente nodo izquierdo (o None)
        self.right = right      # referencia al siguiente nodo derecho(o None)

class ProductsBSTree():
    def __init__(self):
        self.head = None

    def search(self, id: int) -> Product:
        return self._buscar(self.head, id)
    
    def _buscar(self, node: NodeTree, id: int) -> Product:
        if node is None:
            return None
        if node.value.id == id:
            return node.value
        if id < node.value.id:
            return self._buscar(node.left, id)
        return self._buscar(node.right, id)

    def add(self, product: Product) -> int:
        self.head = self._agregar(self.head, product)
        return product.id

    def _agregar(self, node, product: Product):
        if node is None:
            return NodeTree(product)

        if product.id < node.value.id:
            node.left = self._agregar(node.left, product)
        else:
            if product.id > node.value.id:
                node.right = self._agregar(node.right, product)
        return node

cache_tree: ProductsBSTree = None

def get_cache_products():
    global cache_tree
    if cache_tree is None:
        reset_cache_tree()
    return cache_tree

def reset_cache_tree():
    global cache_tree
    cache_tree = ProductsBSTree()
    products = get_product_list()
    random.shuffle(products)
    for product in products:
        cache_tree.add(product)


#  Testing
# class ProductsBSTreeTest:
#     def __init__(self):
#         self.root = None

    # def addToTree(self, value) -> None:
    #     if self.root == None:
    #         self.root = NodeTree(value)
    #     else:
    #         self.add(self.root, value)

    # def add(self, node, value):
    #     if node is None:
    #         node = NodeTree(value)
    #         return node

    #     if node.value > value:
    #         new_node = self.add(node.left, value)
    #         if (node.left is None):
    #             node.left = new_node

    #     if node.value < value:
    #         new_node = self.add(node.right, value) 
    #         if (node.right is None):
    #             node.right = new_node


    # def search_node(self, value):
    #     if self.root == None:
    #         return "Node Not Found / lista vacia"
    #     else:
    #         return self.search(self.root, value)

    # def search(self, node: NodeTree, value):
    #     if node.value == value:
    #         return node
       
    #     if node.value > value:
    #         if node.left is None:
    #             return "Node Not Found"
    #         else:
    #             return self.search(node.left, value)
        
    #     if node.value < value:
    #         if node.right is None:
    #             return "Node Not Found"
    #         else:
    #             return self.search(node.right, value)


