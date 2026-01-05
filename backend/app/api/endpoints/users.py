from fastapi import APIRouter, Depends

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.users import User
from backend.app.schemas.users import UserResponse
from backend.app.dependencies.db import get_db
from backend.app.services import users_service, auth
from backend.app.auth.rbac import require_role

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse], dependencies=[Depends(require_role("admin"))])

async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users

@router.get('/active-high-tier', response_model=list[UserResponse],  dependencies=[Depends(require_role("admin"))])
async def read_high_tier_active_users(db: AsyncSession = Depends(get_db)):
    return await users_service.get_active_high_tier_users(db)

@router.get('/users-by-email-domain', response_model=list[UserResponse],  dependencies=[Depends(require_role("admin"))])
async def get_users_from_email_domain(db: AsyncSession = Depends(get_db), domain: str = None):
    return await users_service.get_users_by_email_domain(db, domain)

@router.get('/orders-by-user-email', dependencies=[Depends(require_role("customer", "employee"))])
async def get_orders_by_user_email(db: AsyncSession = Depends(get_db), email:str = None):
    return await users_service.get_orders_by_user_email(db, email)

@router.get('/user-by-order-count',  dependencies=[Depends(require_role("admin"))])
async def get_users_by_order_count(db: AsyncSession= Depends(get_db), order_count:int = None):
    return await users_service.get_user_by_order_count(db, order_count)

@router.get('/associated-orders',  dependencies=[Depends(require_role("admin"))])
async def get_users_and_associated_orders(db: AsyncSession = Depends(get_db)):
    return await users_service.get_users_and_associated_orders(db)

@router.get('/email-domains',  dependencies=[Depends(require_role("admin"))])
async def get_distinct_user_email_domains(db: AsyncSession = Depends(get_db)):
    return await users_service.get_distinct_user_email_domains(db)

@router.get("/spent-more-than", response_model=list[UserResponse],  dependencies=[Depends(require_role("admin"))])
async def get_users_spent_more_than(db: AsyncSession = Depends(get_db), total_spend:int = None):
    return await users_service.get_users_by_total_spend(db, total_spend)


@router.patch("/set-user-password",  dependencies=[Depends(require_role("admin"))])
async def set_user_password(db: AsyncSession = Depends(get_db), email: str=None, password:str=None):
    return await users_service.set_user_password(db, email, password)
