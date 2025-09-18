from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AccessoryDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    product_brand: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None

