from fastapi import FastAPI
from backend.app.api.endpoints.users import router as users_router
from backend.app.api.endpoints.products import router as products_router
from backend.app.api.endpoints.inventory import router as inventory_router
from backend.app.api.endpoints.admin import router as admin_router
from backend.app.api.endpoints.analytics import router as analytics_router
from backend.app.api.endpoints.review import router as review_router
from backend.app.api.endpoints.order import router as order_router
from backend.app.api.endpoints.auth import router as auth_router

def init_routers(app: FastAPI) -> None:
    app.include_router(users_router)
    app.include_router(products_router)
    app.include_router(inventory_router)
    app.include_router(admin_router)
    app.include_router(analytics_router)
    app.include_router(review_router)
    app.include_router(order_router)
    app.include_router(auth_router)


__all__ = [
    "init_routers",
]
