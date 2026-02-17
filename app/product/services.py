from app.product.models import Product
from app.product.schemas import ProductBase
from sqlalchemy.ext.asyncio import AsyncSession

async def create_product(session : AsyncSession, product: ProductBase):
    new_product = Product(
        name= product.name,
        description= product.description,
        price= product.price
    )
    session.add(new_product)
    await session.commit()
    await session.refresh(new_product)
    return new_product 