from fastapi import APIRouter, Depends
from backend.app.dependencies.db import get_db
from backend.app.services import orders_service
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models.users import User
from backend.app.dependencies.auth import get_current_user
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/orders', tags=["Orders"])

@router.get("/", summary="Get orders with optional filters")
async def get_orders(db:AsyncSession = Depends(get_db),
                     order_id: int = None,
                     user_email: str = None,
                     weekend: bool = None,
                     category: bool = None
                     ):
    if order_id is not None:
            return await orders_service.get_order_items_by_order_id(db, order_id)

    if user_email is not None:
            return await orders_service.get_orders_by_user_email(db, user_email)
    
    if weekend:
         return await orders_service.get_all_weekend_orders(db)
    
    if category:
         return await orders_service.get_all_orders_by_category(db)

    return await orders_service.get_orders_with_formatted_date(db)


@router.get('/formatted-dates', dependencies=[Depends(require_role("employee", "admin"))])
async def get_orders_formatted_date(db:AsyncSession=Depends(get_db)):
    return await orders_service.get_orders_with_formatted_date(db)

@router.get('/metrics/days-since-pervious', dependencies=[Depends(require_role("employee", "admin"))])
async def get_days_since_user_previous_order(db: AsyncSession=Depends(get_db)):
    return await orders_service.day_since_pervious_order_per_user(db)

@router.get('/metrics/bad-orders',dependencies=[Depends(require_role("admin"))])
async def get_bad_orders(db: AsyncSession = Depends(get_db)):
    return await orders_service.get_bad_orders(db)