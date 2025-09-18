from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class MonitorDisplayDto(BaseModel):
    # general product info
    product_name: Optional[str] = None
    product_sku: Optional[str] = None
    product_price: Optional[float] = None
    # item specifics
    brand: Optional[str] = None
    display_size: Optional[str] = None
    panel_size: Optional[str] = None
    resolution: Optional[str] = None
    resolution_type: Optional[str] = None
    display_color: Optional[str] = None
    brightness: Optional[str] = None
    contrast_ratio: Optional[str] = None
    aspect_ratio: Optional[str] = None
    response_time: Optional[str] = None
    refresh_rate: Optional[str] = None
    screen_curvature: Optional[str] = None
    pixel_pitch_HxV: Optional[str] = None
    viewing_angle: Optional[str] = None
    color_gamut: Optional[str] = None
    display_surface: Optional[str] = None
    flicker_free: Optional[str] = None
    low_blue_light: Optional[str] = None
    connectivity: Optional[str] = None
    signal_frequency: Optional[str] = None
    optimum_resolution: Optional[str] = None
    build_in_speaker: Optional[str] = None
    power_consumption: Optional[str] = None
    mechanical: Optional[str] = None
    dimension_WxHxD: Optional[str] = None
    weight_Esti: Optional[str] = None
    color: Optional[str] = None
    warranty: Optional[str] = None
    # additional info to track
    scrap_url: Optional[str] = None
    scrap_date: Optional[datetime] = None
    category: Optional[str] = None

    @classmethod
    def get_table_data(cls) -> list[str]:
        table_data: list[str] = [ "Brands","Display Size (in.)","Panel Size (in.)","Resolution","Resolution Type",
            "Display color","Brightness","Contrast ratio","Aspect Ratio","Response Time","Refresh Rate","Screen Curvature",
            "Pixel Pitch (H x V)","Viewing Angle (CR≧10)","Color Gamut","Display Surface","Flicker free","Low Blue Light",
            "Connectivity","Signal Frequency","Optimum Resolution","Built-in Speaker","Power Consumption","Mechanical",
            "Dimension (W x H x D)","Weight (Esti.)","Color","Warranty"]

        return table_data