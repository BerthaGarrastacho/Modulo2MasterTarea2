from fastapi import APIRouter, Depends
from database.cache.cache_orders import OrdersLinkedList, get_cache_orders

router = APIRouter(tags=["linked_list"])

@router.get("/view-linked-list")
def get_test(list: OrdersLinkedList = Depends(get_cache_orders)):
    return list