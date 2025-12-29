from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

async def update_product_quantity_by_inventory_and_warehouse(db: AsyncSession, quantity_on_hand:int, product_id:int, warehouse_id: int) -> dict:
    '''
        update quantity on hand for product with product_id on warehouse warehouse_id
    '''

    query = text(
        '''
            update inventory
            set quantity_on_hand = :quantity
            where product_id =:product_id and warehouse_id =:warehouse_id;
        '''
    )

    try:
        async with db.begin():
            await db.execute(
                query,
                {
                    "quantity": quantity_on_hand,
                    "product_id": product_id,
                    "warehouse_id": warehouse_id
                }
            )
        return {"status": "success", "message": "Updated successfully"}
    except SQLAlchemyError as e:
        return {"status": "error", "message": f"Error updating: {str(e)}"}

async def get_quantity_on_warehouse_and_cities(db: AsyncSession) -> list[dict]:
    '''
        get quantity on warehouse for ny, la and toronto
    '''

    query = text(
        '''
            select p.name,
            sum(case when w.city='New York' then i.quantity_on_hand else 0 end) as ny,
            sum(case when w.city='Los Angeles' then i.quantity_on_hand else 0 end) as la,
            sum(case when w.city='Toronto' then i.quantity_on_hand else 0 end) as austin
            from inventory i join warehouses as w
            on i.warehouse_id=w.warehouse_id
            join products as p on p.product_id=i.product_id
            group by p.name;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

async def get_duplicate_product_in_inventory(db: AsyncSession) -> list[dict]:
    '''
        get products that are duplicated in same warehouse
    '''

    query = text(
        '''
            select product_id, warehouse_id, count(*) as occurence from inventory
            group by product_id, warehouse_id
            having occurence > 1;
        '''
    )

    result = await db.execute(query)
    rows = result.all()

    return [dict(row._mapping) for row in rows]

