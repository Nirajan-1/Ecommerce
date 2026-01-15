from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from fastapi import HTTPException
from backend.app.models.users import User
from backend.app.auth.password_utils import verify_password
from backend.app.auth.jwt import create_access_token, create_refresh_token

async def login_user(db: AsyncSession, email:str, password:str):
    user_query = text(
        '''
            select * from users where email = :email
        '''
    )
    result = await db.execute(user_query,{"email":email})
    user = result.mappings().one_or_none()
    print(user.password_hash)
    if not user or not verify_password(user.password_hash, password):
        raise HTTPException(status_code=401, detail="Invalid password")
    
    access_token = create_access_token({"sub": str(user.user_id)})
    refresh_token = create_refresh_token({"sub": str(user.user_id)}
    )
    return {
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }

