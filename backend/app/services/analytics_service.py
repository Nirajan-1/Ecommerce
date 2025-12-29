from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

async def get_total_revenve_for_delivered_orders(db: AsyncSession) -> list[dict]:
    '''
        get total revenue for all deliverd orders
    '''

    query = text(
        '''
            select sum(grand_total) as total_amount 
            from orders 
            where status='DELIVERED';
        '''
    )

    result = await db.execute(query)
    total = result.scalar_one()

    return total



async def get_total_revenue_per_category(db: AsyncSession) -> list[dict]:
    '''
        get total revenue per category of products
    '''

    query = text(
        '''
            with total_product_sales as (
            select product_id, sum(quantity*unit_price_at_purchase) as total_sales
            from order_items group by product_id
            )
            select c.name as category_name, sum(total_sales) as total_category_sales
            from total_product_sales as t_p_c join products as p 
            on t_p_c.product_id = p.product_id
            join categories as c on p.category_id=c.category_id
            group by c.name;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_running_total_of_daily_revenue(db: AsyncSession) -> list[dict]:
    '''
        get running total for daily revenue
    '''

    query = text(
        '''
            select order_date,
            sum(daily_revenue) over(order by order_date) as running_total
            from(
                select Date(order_date) as order_date, sum(grand_total) as daily_revenue
                from orders
                group by Date(order_date)
            ) as daily_revenue_table
            order by order_date;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

