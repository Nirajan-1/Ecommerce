from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from backend.app.auth.password_utils import hash_password

async def get_active_high_tier_users(db: AsyncSession) -> list[dict]:
    """
    Fetch all active users with GOLD or PLATINUM tier.
    Returns a list of user dicts.
    """
    query = text("""
        SELECT * FROM users 
        WHERE (tier='GOLD' OR tier='PLATINUM') AND is_active=1;
    """)

    
    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]  


async def get_users_by_email_domain(db:AsyncSession, domain: str) -> list[dict]:
    '''
    get all users from a certain domain example: @tech.com
    returns a list of user dict
    '''
    query = text(
       '''
       select * from users
       where email like :pattern
       '''
    )

    
    result = await db.execute(query, {"pattern": f"%{domain}"})
    rows = result.all()

    return [dict(row._mapping) for row in rows]



async def get_user_by_order_count(db:AsyncSession, order_count: int) -> list[dict]:
    '''
        gets users having more orders than order_count
    '''

    query = text(
        '''
        select user_id, count(user_id) as product_orders 
        from orders 
        group by user_id 
        having product_orders>:order_count;
        '''
    )

    result = await db.execute(query, {"order_count":order_count})
    rows = result.all()

    return[dict(row._mapping) for row in rows]


async def get_users_and_associated_orders(db: AsyncSession):

    query = text(
        '''
           select u.*, o.order_id 
           from users as u left join orders as o on u.user_id=o.user_id;
 
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return[dict(row._mapping) for row in rows]

async def get_distinct_user_email_domains(db: AsyncSession) -> list[dict]:

    '''
    get all distinct user email domains
    '''

    query = text(
        '''
        select distinct substring(email, locate('@', email)) as email 
        from users;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return[dict(row._mapping) for row in rows]

async def get_users_by_total_spend(db:AsyncSession, total_spend: int) -> list[dict]:
    '''
    get all users whose total spend is greater than total_spend
    '''

    query = text(
        '''
        with total_per_user as
        (
            select o.user_id, sum(o_i.quantity*o_i.unit_price_at_purchase) as total_spend
            from orders as o join order_items as o_i
            on o.order_id=o_i.order_id
            group by user_id
        )
        select u.full_name, tpu.total_spend from
        users as u join total_per_user as tpu
        on u.user_id=tpu.user_id
        where tpu.total_spend>:total_spend;
        '''
    )

    result = await db.execute(query, {"total_spend": total_spend})
    rows = result.all()

    return [dict(row._mapping) for row in rows]




async def set_user_password (db: AsyncSession, email:str, password:str):
    existing_user_query = text(
        '''
            select * from users where email=:email
        '''
    )

    set_password_query = text(
        '''
            update users set password_hash =:hashed_password where email=:email;
        '''
    )

    
    result = await db.execute(existing_user_query, {"email": email})
    
    user = result.mappings().one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    if user["password_hash"]is not None:
        raise HTTPException(status_code=400, detail="Password already set")
    
    password_hash = hash_password(password)

    
    await db.execute(set_password_query, {"hashed_password":password_hash, "email":email})
    await db.commit()
    return {"message": "Password set sucessfully"}  
         