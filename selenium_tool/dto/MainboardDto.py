from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MainboardDto(BaseModel):
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    brand: Optional[str] = None
    cpu_support: Optional[str] = None
    cpu_socket: Optional[str] = None
    chipset: Optional[str] = None
    memory_slots: Optional[str] = None
    memory_type: Optional[str] = None
    max_memory: Optional[str] = None
    onboard_graphics: Optional[str] = None
    onboard_audio_chipset: Optional[str] = None
    audio_channels: Optional[str] = None
    expansion_slots: Optional[str] = None
    storage: Optional[str] = None
    rear_panel_io: Optional[str] = None
    lan_chipset: Optional[str] = None
    lan_speed: Optional[str] = None
    dimensions: Optional[str] = None
    power_pin: Optional[str] = None
    form_factor: Optional[str] = None
    warranty: Optional[str] = None
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None

