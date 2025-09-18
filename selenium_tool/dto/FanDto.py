from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class FanDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    dimension_WDH: Optional[str] = None
    fan_size: Optional[str] = None
    fan_speed: Optional[str] = None
    fan_life_expectancy: Optional[str] = None
    fan_air_flow: Optional[str] = None
    fan_noise: Optional[str] = None
    fan_led_color: Optional[str] = None
    fan_connector: Optional[str] = None
    fan_model: Optional[str] = None
    fan_type: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None


