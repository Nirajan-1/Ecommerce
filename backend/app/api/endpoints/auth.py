from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.app.dependencies.db import get_db
from backend.app.schemas.auth import UserLogin, TokenResponse
from backend.app.services.auth import login_user
from backend.app.auth.jwt import decode_token, create_access_token


router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/tokens", response_model=TokenResponse)
async def login(payload: UserLogin, db:AsyncSession=Depends(get_db)):
    return await login_user(db, payload.email, payload.password)

@router.post("/tokens/refresh")
async def refresh_token(refresh_token: str):
    payload = decode_token(refresh_token)
    user_id = payload["sub"]

    new_access = create_access_token({"sub": user_id})

    return {"access_token": new_access}