from pydantic import BaseModel
from typing import Optional
from datetime import datetime



class CaseDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    model: Optional[str] = None
    form_factor: Optional[str] = None
    mainboard_support: Optional[str] = None
    vga_support: Optional[str] = None
    cpu_cooler_support: Optional[str] = None
    power_supply_support: Optional[str] = None
    front_io: Optional[str] = None
    expansion_slots: Optional[str] = None
    drive_bays_support: Optional[str] = None
    fan_installment: Optional[str] = None
    fan_support: Optional[str] = None
    radiator_support: Optional[str] = None
    color: Optional[str] = None
    dimensions_DWH: Optional[str] = None
    weight: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None