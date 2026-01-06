from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.dependencies.db import get_db
from backend.app.services import inventory_service
from backend.app.auth.rbac import require_role
from backend.app.models.users import User

router = APIRouter(prefix='/inventory', tags=["Inventory"], dependencies=[Depends(require_role("admin", "employee"))])

@router.patch('/items/{product_id}', summary="Update product quntity for a warehouse")
async def update_product_quantity(db: AsyncSession =Depends(get_db), quantity_on_hand:int=None, product_id:int=None, warehouse_id:int=None):
    return await inventory_service.update_product_quantity_by_inventory_and_warehouse(db, quantity_on_hand, product_id, warehouse_id)

@router.get('/quantities', summary="Get product qunatities by warehouse in cities")
async def get_product_quantity_on_warehouse_and_cities(db: AsyncSession = Depends(get_db)):
    return await inventory_service.get_quantity_on_warehouse_and_cities(db)

@router.get('/duplicates', summary="Get duplicate products in inventory")
async def get_duplicate_product_in_inventory(db: AsyncSession = Depends(get_db)):
    return await inventory_service.get_duplicate_product_in_inventory(db)

