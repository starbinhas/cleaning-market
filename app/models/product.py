from decimal import Decimal

from pydantic import BaseModel


class ProductSearchResult(BaseModel):
    product_id: int
    name: str
    brand: str | None
    size: str | None
    category: str
    sale_price: Decimal
    available: bool