from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class HardDiskDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    form_factor: Optional[str] = None
    capacity: Optional[str] = None
    interface: Optional[str] = None
    rotational_speed: Optional[str] = None
    dimensions_width_depth_height: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None