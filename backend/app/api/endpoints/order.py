from fastapi import APIRouter, Depends
from backend.app.dependencies.db import get_db
from backend.app.services import orders_service
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models.users import User
from backend.app.dependencies.auth import get_current_user
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/order', tags=["Orders"])

@router.get('/orders-by-user-email', dependencies=[Depends(get_current_user)])
async def get_orders_by_user_email(db: AsyncSession = Depends(get_db), email:str=None):
    return await orders_service.get_orders_by_user_email(db, email)

@router.get('/get-order-by-id', dependencies=[Depends(get_current_user)])
async def get_orders_by_order_id(db:AsyncSession=Depends(get_db), order_id:int=None):
    return await orders_service.get_order_items_by_order_id(db, order_id)

@router.get('/weekend-orders', dependencies=[Depends(require_role("employee", "admin"))])
async def get_all_weekend_orders(db:AsyncSession=Depends(get_db)):
    return await orders_service.get_all_weekend_orders(db)

@router.get('/formatted-date', dependencies=[Depends(require_role("employee", "admin"))])
async def get_orders_formatted_date(db:AsyncSession=Depends(get_db)):
    return await orders_service.get_orders_with_formatted_date(db)

@router.get('/day-since-user-previous-order', dependencies=[Depends(require_role("employee", "admin"))])
async def get_days_since_user_previous_order(db: AsyncSession=Depends(get_db)):
    return await orders_service.day_since_pervious_order_per_user(db)

@router.get('/order-by-category', dependencies=[Depends(require_role("employee", "admin"))])
async def get_orders_by_category(db: AsyncSession = Depends(get_db)):
    return await orders_service.get_all_orders_by_category(db)

@router.get('/bad-orders',dependencies=[Depends(require_role("admin"))])
async def get_bad_orders(db: AsyncSession = Depends(get_db)):
    return await orders_service.get_bad_orders(db)