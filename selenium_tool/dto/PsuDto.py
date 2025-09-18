from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class PSUDto(BaseModel):
    """Data Transfer Object for Power Supply Unit (PSU) products."""

    # General product info
    product_name: Optional[str] = Field(None, description="Full product name")
    product_sku: Optional[str] = Field(None, description="Stock Keeping Unit")
    product_price: Optional[float] = Field(None, description="Product price in THB")

    # Item specifics
    brand: Optional[str] = Field(None, description="Manufacturer brand")
    energy_efficient: Optional[str] = Field(None, description="Energy efficiency rating (e.g., 80+ Gold)")
    modular: Optional[str] = Field(None, description="Modular type (Full, Semi, Non-Modular)")
    continuous_power_w: Optional[str] = Field(None, alias="Continuous Power (W)")
    psu_form_factor: Optional[str] = Field(None, description="PSU form factor (e.g., ATX, SFX)")
    input_current: Optional[str] = Field(None, description="Input current")
    input_frequency: Optional[str] = Field(None, description="Input frequency")
    mb_connector: Optional[str] = Field(None, description="Motherboard connector type")
    cpu_connector: Optional[str] = Field(None, description="CPU connector type")
    pci_e_connector: Optional[str] = Field(None, description="PCIe connector type")
    sata_connector: Optional[str] = Field(None, description="SATA power connector count/type")
    fan_size: Optional[str] = Field(None, description="Fan size (mm)")
    dimension_whd: Optional[str] = Field(None, description="Dimensions (W x H x D)")
    weight: Optional[str] = Field(None, description="Weight of PSU")
    warranty: Optional[str] = Field(None, description="Warranty period")

    # Additional metadata
    scrap_url: Optional[str] = Field(None, description="Source URL where product was scraped")
    scrap_date: Optional[datetime] = Field(None, description="Scraping timestamp")
    category: Optional[str] = Field("PSU", description="Product category")

    class Config:
        populate_by_name = True  # allow alias (Continuous Power (W)) to be set via field name
        arbitrary_types_allowed = True
