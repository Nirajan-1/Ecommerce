from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.dependencies.db import get_db
from backend.app.services import analytics_service
from sqlalchemy.exc import SQLAlchemyError
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/analytics', tags=["Analytics"], dependencies=[Depends(require_role("admin"))])

@router.get('/total-revenue-delivered-orders')
async def get_total_revenve_for_delivered_orders(db: AsyncSession = Depends(get_db)):
        return await analytics_service.get_total_revenve_for_delivered_orders(db)

@router.get('/total-revenue-per-category')
async def get_total_revenue_per_category(db: AsyncSession = Depends(get_db)):
    return await analytics_service.get_total_revenue_per_category(db)

@router.get('/running-total-daily-revenue')
async def get_running_total_of_daily_revenue(db: AsyncSession = Depends(get_db)):
    return await analytics_service.get_running_total_of_daily_revenue(db)
