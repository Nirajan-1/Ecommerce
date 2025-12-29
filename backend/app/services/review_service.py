from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

async def delete_spam_reviews(db: AsyncSession) -> None:
    '''
        delete all reviews with 1 rating but good comments
    '''

    query = text(
        '''
           DELETE FROM reviews
           WHERE rating = 1 
           AND (comment LIKE '%Great%' OR comment LIKE '%Best%'); 
        '''
    )

    async with db.begin():
        await db.execute(query)
    
    