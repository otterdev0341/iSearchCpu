from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class MouseDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    tilt_scroll_function: Optional[str] = None
    scroll_wheel: Optional[str] = None
    macro_keys: Optional[str] = None
    interface: Optional[str] = None
    sensor_resolution: Optional[str] = None
    color: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None

    @classmethod
    def get_table_data(cls) -> list[str] :
        table_data: list[str] = ["Brand","Tilt scroll function","Scroll Whell","Macro Keys",
                                 "Interface","Sensor Resolution","Color","Warranty"]
        return table_data