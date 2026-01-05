from fastapi import APIRouter, Depends

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.schemas.products import ProductResponse
from backend.app.dependencies.db import get_db
from backend.app.services import products_service
from backend.app.dependencies.auth import get_current_user
from backend.app.auth.rbac import require_role

router = APIRouter(prefix="/products", tags=["Products"])

@router.get('/between-price-range', response_model=list[ProductResponse], dependencies=[Depends(get_current_user)])
async def get_products_between_price_range(db: AsyncSession = Depends(get_db), lower_bound: int=None, upper_bound: int=None):
    return await products_service.get_products_in_price_range(db, lower_bound, upper_bound)


@router.get('/top-n-heaviest-products', response_model=list[ProductResponse], dependencies=[Depends(get_current_user)])
async def get_top_n_heaviest_products(db: AsyncSession = Depends(get_db), top_n:int=None):
    return await products_service.get_top_n_heaviest_product(db, top_n)

@router.get('/product-with-category', dependencies=[Depends(get_current_user)])
async def get_products_with_category(db: AsyncSession = Depends(get_db)):
    return await products_service.get_product_with_category_name(db)

@router.get('/avg-price-by-categoryId',dependencies=[Depends(get_current_user)])
async def get_avg_product_price_by_category_id(db: AsyncSession = Depends(get_db), category_id:int=None):
    return await products_service.get_avg_price_of_product_category_by_id(db, category_id)

@router.get('/highest-priced-product', response_model=list[ProductResponse],dependencies=[Depends(get_current_user)])
async def get_products_with_highest_price(db:AsyncSession = Depends(get_db)):
    return await products_service.get_product_with_highest_price(db)

@router.get('/search-vector',dependencies=[Depends(get_current_user)])
async def get_search_vector_proucts(db: AsyncSession = Depends(get_db)):
    return await products_service.get_search_vector_products(db)

@router.get('/rank-per-category', dependencies=[Depends(require_role("admin", "employee"))])
async def get_product_rank_per_category(db: AsyncSession = Depends(get_db)):
    return await products_service.get_ranked_product_price_by_category(db)

@router.get('/discontinued-products', response_model=list[ProductResponse],dependencies=[Depends(require_role("admin", "employee"))])
async def get_discontinued_products(db: AsyncSession = Depends(get_db)):
    return await products_service.get_discontinued_products(db)

@router.get('/count-per-category', dependencies=[Depends(require_role("admin", "employee"))])
async def get_product_per_category(db: AsyncSession = Depends(get_db)):
    return await products_service.get_prodcut_count_per_category(db)

