from fastapi import APIRouter, Depends

from database.cache.cache_products import get_cache_products

router = APIRouter(tags=["TreeBS"])

@router.get("/view-tree")
def get_test_tree(tree = Depends(get_cache_products)):
    return tree