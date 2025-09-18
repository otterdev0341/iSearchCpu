from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AirCoolerDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brands: Optional[str] = None
    model: Optional[str] = None
    cpu_socket: Optional[str] = None
    dimensions: Optional[str] = None
    heatpipes_quantity_and_material: Optional[str] = None
    fan_dimensions: Optional[str] = None
    fan_quantity: Optional[str] = None
    fan_speed: Optional[str] = None
    fan_air_flow: Optional[str] = None
    fan_pressure: Optional[str] = None
    fan_noise_level: Optional[str] = None
    fan_power_connector: Optional[str] = None
    led_lighting: Optional[str] = None
    cooler_type: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None


