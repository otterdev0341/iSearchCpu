from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class KeyboardDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    connectivity: Optional[str] = None
    lighting: Optional[str] = None
    localization: Optional[str] = None
    dimension: Optional[str] = None
    weight: Optional[str] = None
    type: Optional[str] = None
    wired_wireless: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None

    @classmethod
    def get_table_data(cls) -> list[str]:
        table_data: list[str] = ["Brand","Connectivity","Lighting","Localization","Dimension",
                                 "Weight.","Type","WIRED/WIRELESS","Warranty"]
        return table_data

