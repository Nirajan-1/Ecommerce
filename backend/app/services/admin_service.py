from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def explain_orders_by_order_date(db: AsyncSession, order_date: str):
    '''
        run explain analyze on orders for a specific date
    '''

    query = text(
        '''
            explain analyze
            select * from orders where order_date=:order_date;
        '''
    )

    
    result =  await db.execute(query, {"order_date": order_date})
    return result.all()

async def create_order_index(db: AsyncSession) -> None:
    '''
        created index on orders by order_date
    '''

    query = text(
        '''
            create index if not exists idx_orders_order_date on orders(order_date)
        '''
    )

    async with db.begin():
        await db.execute(query)

async def create_inventory_index_on_product_id_and_warehouse_id(db: AsyncSession) -> None:
    '''
        create a composite index on invetory using product_id and warehouse_id
    '''

    query = text(
        '''
            create index if not exists idx_inventory on inventory(product_id,warehouse_id)
        '''
    )

    async with db.begin():
        await db.execute(query)


async def create_shipment_view(db: AsyncSession) -> None:
    '''
        third party view for logistic partners masking cusomter email
    '''

    query = text(
        '''
            create view shipment_view as
            select s.shipment_id, s.order_id, s.carrier_id, s.tracking_number, o.order_date, 
            concat('****', substring(u.email, locate('@', u.email))) as user
            from users as u join orders as o on u.user_id=o.user_id
            join shipments as s on o.order_id=s.order_id;
        '''
    )

    async with db.begin():
        await db.execute(query)

        