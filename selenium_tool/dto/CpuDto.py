from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CpuDto(BaseModel):
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    brand: Optional[str] = None
    series: Optional[str] = None
    processor_number: Optional[str] = None
    cores_threads: Optional[str] = None
    base_frequency: Optional[str] = None
    max_turbo_frequency: Optional[str] = None
    l2_cache: Optional[str] = None
    l3_cache: Optional[str] = None
    graphics_models: Optional[str] = None
    architecture_64_support: Optional[str] = None
    cpu_cooler: Optional[str] = None
    default_tdp: Optional[str] = None
    maximum_turbo_power: Optional[str] = None
    warranty: Optional[str] = None
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None