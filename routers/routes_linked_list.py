from fastapi import APIRouter, Depends
from database.cache.cache_orders import LinkedList, OrdersLinkedList, get_cache_orders

router = APIRouter(tags=["linked_list"])

@router.get("/test")
def get_test(list: OrdersLinkedList = Depends(get_cache_orders)):
    return list.pedidos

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