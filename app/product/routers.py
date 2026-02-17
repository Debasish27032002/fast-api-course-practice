from fastapi import APIRouter 
from app.db.config import SessionDep

from app.product.schemas import ProductBase, ProductRead
from app.product.services import create_product

router = APIRouter(prefix="/products", tags=["products"]) 


@router.post("/create", response_model = ProductRead)
async def create_product_endpoint(session: SessionDep, product: ProductBase):
    new_product = await create_product(session, product)
    return new_product