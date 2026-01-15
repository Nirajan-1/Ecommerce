from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.dependencies.db import get_db
from backend.app.services import analytics_service
from sqlalchemy.exc import SQLAlchemyError
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/analytics', tags=["Analytics"], dependencies=[Depends(require_role("admin"))])

@router.get('/total-revenue', summary="Total revenue for delivered orders")
async def total_revenue(db: AsyncSession = Depends(get_db)):
        return await analytics_service.get_total_revenve_for_delivered_orders(db)

@router.get('/total-revenue-per-category')
async def total_revenue_per_category(db: AsyncSession = Depends(get_db)):
    return await analytics_service.get_total_revenue_per_category(db)

@router.get('/daily-running-total')
async def daily_running_total(db: AsyncSession = Depends(get_db)):
    return await analytics_service.get_running_total_of_daily_revenue(db)
