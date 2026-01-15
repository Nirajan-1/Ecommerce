from fastapi import APIRouter, Depends

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.users import User
from backend.app.schemas.users import UserResponse
from backend.app.dependencies.db import get_db
from backend.app.services import users_service
from backend.app.auth.rbac import require_role

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse], dependencies=[Depends(require_role("admin"))])

async def get_users(db: AsyncSession = Depends(get_db),
                    email_domain: str = None,
                    min_order_count: int = None,
                    min_total_spent: int = None):
    
    if email_domain:
        return await users_service.get_users_by_email_domain(db, email_domain)
    if min_order_count:
        return await users_service.get_user_by_order_count(db, min_order_count)
    if min_total_spent:
        return await users_service.get_users_by_total_spend(db, min_total_spent)

    result = await db.execute(select(User))
    users = result.scalars().all()
    return users

@router.get('/active', response_model=list[UserResponse],  dependencies=[Depends(require_role("admin"))])
async def read_high_tier_active_users(db: AsyncSession = Depends(get_db)):
    return await users_service.get_active_high_tier_users(db)


@router.get('/orders',  dependencies=[Depends(require_role("admin"))])
async def get_users_and_associated_orders(db: AsyncSession = Depends(get_db)):
    return await users_service.get_users_and_associated_orders(db)

@router.get('/domains',  dependencies=[Depends(require_role("admin"))])
async def get_distinct_user_email_domains(db: AsyncSession = Depends(get_db)):
    return await users_service.get_distinct_user_email_domains(db)

@router.patch("/password", dependencies=[Depends(require_role("admin"))])
async def set_user_password(db: AsyncSession = Depends(get_db), email: str=None, password:str=None):
    return await users_service.set_user_password(db, email, password)
