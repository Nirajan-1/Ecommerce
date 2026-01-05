from fastapi import APIRouter, Depends


from backend.app.services import review_service
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.dependencies.db import get_db
from sqlalchemy.exc import SQLAlchemyError
from backend.app.auth.rbac import require_role

router = APIRouter(prefix='/review', tags =["Review"], dependencies=[Depends(require_role("admin"))])

@router.delete('/delete-spam-reviews')
async def get_spam_reviews(db: AsyncSession = Depends(get_db)):
    try:
        await review_service.delete_spam_reviews(db)
        return {"status": "success", "message": "Spam reviews deleted successfully"} 
    except SQLAlchemyError as e:
        return {"status":"error", "message":str(e)}
    