from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def get_products_in_price_range(db: AsyncSession, lower_bound: int, upper_bound:int) -> list[dict]:
    '''
    get all products with price in between lower_bound and upper_bound
    '''

    query = text(
        '''
           select * from products 
           where price between :lower_bound and :upper_bound;
        ''' 
    )

    result = await db.execute(query, {"upper_bound":upper_bound, "lower_bound":lower_bound})
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def get_top_n_heaviest_product(db:AsyncSession, top_n: int) -> list[dict]:
    '''
    get top_n heaviest products
    '''

    query = text(
        '''
            select * from products order by weight_kg desc limit 5;
        '''
    )

    result = await db.execute(query, {"top_n":top_n})
    rows = result.all()

    return[dict(row._mapping) for row in rows]

async def get_product_with_category_name(db:AsyncSession) -> list[dict]:

    '''
        get product catalog with category for each product
    '''

    query = text(
        '''
            select p.name as product, p.price, c.name as category 
            from products as p join categories as c on p.category_id=c.category_id;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return[dict(row._mapping) for row in rows]

async def get_avg_price_of_product_category_by_id(db: AsyncSession, category_id: int) -> list[dict]:
    '''
    get average price of products with category_id
    '''

    query = text(
        '''
            select avg(price) as avg_category_price 
            from products 
            where category_id=:category_id;
        '''
    )

    result = await db.execute(query, {"category_id":category_id})
    average_price = result.scalar_one()

    return average_price


async def get_product_with_highest_price(db:AsyncSession) -> list[dict]:
    '''
    get product with highest price among products
    '''

    query = text(
        '''
            select * 
            from products 
            where price = (select max(price) from products);
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def get_search_vector_products(db:AsyncSession) -> list[dict]:
    '''
    get search vector [sku] product_name category_name for products
    '''

    query = text(
        '''
            SELECT
            CONCAT('[', p.sku, '] ', p.name, ' (', c.name, ')') AS search_text
            FROM products p
            JOIN categories c ON p.category_id = c.category_id;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_ranked_product_price_by_category(db: AsyncSession) -> list[dict]:
    '''
    get rank for for product price within each category
    '''

    query= text(
        '''
            select p.name as product_name, c.name as category_name, rank() over(partition by c.category_id order by price desc) as price_rank
            from products as p join categories as c on p.category_id=c.category_id
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def get_discontinued_products(db: AsyncSession) -> list[dict]:
    '''
        get all products with 0 stock but not marked as discontinued
    '''

    query = text(
        '''
            select name, product_id 
            from products 
            where product_id in 
            (
                select product_id
                from inventory
                group by product_id
                having sum(quantity_on_hand) = 0
            ) and is_discontinued = 0;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]


async def get_prodcut_count_per_category(db: AsyncSession) -> list[dict]:
    '''
        get total product count per product category
    '''

    query = text(
        '''
            select category_id, count(product_id) as total_products 
            from products group by category_id;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]