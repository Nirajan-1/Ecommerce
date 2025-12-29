from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

async def get_orders_by_user_email(db: AsyncSession, email: str) -> list[dict]:
    '''
    Retreive orders by user email
    '''

    query = text(
        '''
            select o.*
            from orders as o join users as u on o.user_id=u.user_id 
            where u.email=:userEmail;
        '''
    )

    
    result = await db.execute(query, {"userEmail":email})
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_order_items_by_order_id(db: AsyncSession, order_id: int) -> list[dict]:
    '''
        get all orders items for an order using order_id
    '''

    query = text(
        '''
            select p.name, o_i.quantity, o_i.unit_price_at_purchase 
            from products as p join order_items as o_i on p.product_id=o_i.product_id 
            join orders as o on o.order_id=o_i.order_id
            where o.order_id=:order_id;
        '''
    )

    result = await db.execute(query, {"order_id":order_id})
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_all_weekend_orders(db: AsyncSession) -> list[dict]:
    '''
    get all orders placed on saturday or sunday
    '''

    query = text(
        '''
           select orders.*, date_format(order_date, '%a, %b %D, %Y')  as date from orders
           having date like 'Sat%' or date like 'Sun%'; 
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_orders_with_formatted_date(db: AsyncSession) -> list[dict]:
    '''
        get all orders with order_date formatted as e.g. Mon, Oct 2nd, 2023
    '''

    query = text(
        '''
            select orders.*, date_format(order_date, '%a, %b %D, %Y') 
            as date from orders;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def day_since_pervious_order_per_user(db: AsyncSession) -> list[dict]:
    '''
        get days passed since previous order for all users
    '''

    query = text(
        '''
            SELECT order_id, user_id, order_date,
            DATEDIFF(
                order_date,
                LAG(order_date) OVER (PARTITION BY user_id ORDER BY order_date)
            ) AS last_order_before_days
            FROM orders
            ORDER BY user_id, order_date;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def get_all_orders_by_category(db: AsyncSession) -> list[dict]:
    '''
    get all orders for a category
    '''

    query = text(
        '''
            select * from orders 
            where order_id in 
            (
                select order_id from order_items where product_id in
                (select product_id from products 
                where category_id=(select category_id from categories where name='Electronics'))
            );
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]





async def get_bad_orders(db: AsyncSession) -> list[dict]:
    '''
    get all bad orders i.e. orders marked as delivered but failed payment status
    '''

    query = text(
        '''
            select o.order_id, o.status, p.status
            from orders as o join payments as p
            on o.order_id = p.order_id
            where o.status='DELIVERED' and p.status='FAILED';
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

