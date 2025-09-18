from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SolidStateDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    from_factor: Optional[str] = None
    capacity: Optional[str] = None
    interface: Optional[str] = None
    read_speed: Optional[str] = None
    write_speed: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None