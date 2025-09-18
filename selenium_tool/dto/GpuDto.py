from xmlrpc.client import DateTime

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GpuDto(BaseModel):
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    brands: Optional[str] = None
    gpu_series: Optional[str] = None
    gpu_model: Optional[str] = None
    memory_size: Optional[str] = None
    bus_standards: Optional[str] = None
    open_gl: Optional[str] = None
    cuda_cores: Optional[str] = None
    memory_interface: Optional[str] = None
    boost_clock: Optional[str] = None
    memory_clock: Optional[str] = None
    max_digital_resolution: Optional[str] = None
    hdmi_ports: Optional[str] = None
    display_port: Optional[str] = None
    power_connector: Optional[str] = None
    power_requirement: Optional[str] = None
    dimensions: Optional[str] = None
    warranty: Optional[str] = None
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None