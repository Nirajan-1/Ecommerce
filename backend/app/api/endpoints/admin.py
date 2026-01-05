from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.dependencies.db import get_db
from backend.app.services import admin_service
from sqlalchemy.exc import SQLAlchemyError
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/admin', tags=["Admin"], dependencies=[Depends(require_role("admin"))])

@router.get("/explain-orders")
async def explain_orders(order_date: str, db: AsyncSession = Depends(get_db)):
    return await admin_service.explain_orders_by_order_date(db, order_date)

@router.post("/create-orders-index")
async def orders_index(db: AsyncSession = Depends(get_db)):
    try:
        await admin_service.create_order_index(db)
        return {"status": "success", "message": "Index on orders(order_date) created successfully"}
    except SQLAlchemyError as e:
        return {"status":"error", "message":str(e)}

@router.post("/create-inventory-index")
async def inventory_index(db: AsyncSession = Depends(get_db)):
    try:
        await admin_service.create_inventory_index_on_product_id_and_warehouse_id(db)
        return {"status": "success", "message": "Composite index on inventory(product_id, warehouse_id) created successfully"}
    except SQLAlchemyError as e:
        return {"status":"error", "message":str(e)}


@router.post("/create-shipment-view")
async def shipment_view(db: AsyncSession = Depends(get_db)):
    try:
        await admin_service.create_shipment_view(db)
        return {"status": "success", "message": "Shipment view created successfully"}
    except SQLAlchemyError as e:
        return {"status":"error", "message":str(e)}