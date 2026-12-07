
from functools import lru_cache

from services import services_orders as order_service
from models.model_order import Order

@lru_cache
def get_cache_orders():
    orders = order_service.get_orders()
    return OrdersLinkedList(orders)

class OrdersLinkedList():
    def __init__(self, pedidos: list):
        self.head = None
        self.size = 0
        for pedido in pedidos:
            self.add(self.size, pedido)
        

    def add(self, position: int, order: Order) -> int:
        if position < 0 or position > self.size:
            raise IndexError("Posición fuera de rango")

        nuevo = Node(order)
        if position == 0:
            nuevo.next = self.head
            self.head = nuevo
        else:
            actual = self.head
            for _ in range(position - 1):
                actual = actual.next
            nuevo.next = actual.next
            actual.next = nuevo
        self.size += 1
        return order.id

    def remove(self, position: int) -> Order:
        if position < 0 or position >= self.size:
            raise IndexError("Posición fuera de rango")

        if position == 0:
            valor = self.head.value
            self.head = self.head.next
        else:
            actual = self.head
            for _ in range(position - 1):
                actual = actual.next
            valor = actual.next.value
            actual.next = actual.next.next
        self.size -= 1
        return valor

    def get(self, position: int) -> Order:
        if position < 0 or position >= self.size:
            raise IndexError("Posición fuera de rango")

        actual = self.head
        for _ in range(position):
            actual = actual.next
        return actual.value

class Node:
    def __init__(self, value, next=None):
        self.value = value    # dato que guarda el nodo
        self.next = next      # referencia al siguiente nodo (o None)

# Testing
# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.size = 0

    # def addToPosition(self, value, position: int) -> None:
    #     if position < 0 or position > self.size:
    #         raise IndexError("Posición fuera de rango")

    #     nuevo = Node(value)
    #     if position == 0:
    #         nuevo.next = self.head     
    #         self.head = nuevo
    #     else:
    #         actual = self.head
    #         for _ in range(position - 1):
    #             actual = actual.next
    #         nuevo.next = actual.next
    #         actual.next = nuevo
    #     self.size += 1

    # def remove(self, position: int) -> None:
    #     if position < 0 or position > self.size:
    #         raise IndexError("Posición fuera de rango")
        
    #     if position == 0 and self.size > 0:
    #         self.head = self.head.next
    #     else:
    #         actual = self.head
    #         for _ in range(position - 1):
    #             actual = actual.next
    #         actual.next = actual.next.next
    #     self.size -= 1

    # def get_on_position(self, position: int):
    #     if position < 0 or position > self.size:
    #         raise IndexError("Posición fuera de rango")
    #     if position >= 0 and self.size >= 0:
    #         actual = self.head
    #         for _ in range(position):
    #             actual = actual.next
    #         newValor = actual.value
    #     return newValor
            
    
    # def to_list(self) -> list:
    #     valores = []
    #     actual = self.head
    #     while actual is not None:
    #         valores.append(actual.value)
    #         actual = actual.next
    #     return valores

    # def to_dict(self) -> dict:
    #     return {
    #         "lista": self.to_list(),
    #         "size": self.size,
    #     }