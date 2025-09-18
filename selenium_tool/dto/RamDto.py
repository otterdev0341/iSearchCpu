from pydantic import BaseModel
from typing import Optional
from  datetime import datetime

class RamDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    #item specifics
    brand: Optional[str] = None
    memory_series: Optional[str] = None
    memory_capacity: Optional[str] = None
    speed: Optional[str] = None
    memory_type: Optional[str] = None
    cas_latency: Optional[str] = None
    tested_latency: Optional[str] = None
    spd_voltage: Optional[str] = None
    memory_color: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None


