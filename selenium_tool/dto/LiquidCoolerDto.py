from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LiquidCoolerDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    cooler_model: Optional[str] = None
    exterior_color: Optional[str] = None
    cpu_socker: Optional[str] = None
    radiator_dimensions: Optional[str] = None
    radiator_material: Optional[str] = None
    block_material: Optional[str] = None
    radiator_size: Optional[str] = None
    pump_dimensions: Optional[str] = None
    pump_speed: Optional[str] = None
    fan_dimensions: Optional[str] = None
    fan_quality: Optional[str] = None
    fan_speed: Optional[str] = None
    fan_airflow: Optional[str] = None
    fan_noise: Optional[str] = None
    fan_connector: Optional[str] = None
    tdp: Optional[str] = None
    cooler_type: Optional[str] = None
    warranty: Optional[str] = None

    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None


