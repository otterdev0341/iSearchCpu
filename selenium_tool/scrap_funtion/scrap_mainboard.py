import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium_tool.dto.MainboardDto import MainboardDto

from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import (
    scrap_product_item_name,
    scrap_product_item_sku,
    scrap_product_item_price,
)


def scrap_main_board_info(web_driver: webdriver.Chrome) -> MainboardDto:
    time.sleep(2)

    table_data = [
        "Brands", "CPU Support", "CPU Socket", "Chipset", "Memory Slots",
        "Memory Type", "Max Memory", "Onboard Graphics", "Onboard Audio Chipset",
        "Audio Channels", "Expansion Slots", "Storage", "Rear Panel I/O",
        "LAN Chipset", "LAN Speed", "Dimensions", "Power Pin", "Form Factor", "Warranty"
    ]

    result = MainboardDto()

    # Basic info
    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.scrap_url = web_driver.current_url
    result.category = "Mainboard"
    result.scrap_date = get_current_bangkok_time()

    # Mapping table key -> MainboardDto attribute
    key_attr_map = {
        "Brands": "brand",
        "CPU Support": "cpu_support",
        "CPU Socket": "cpu_socket",
        "Chipset": "chipset",
        "Memory Slots": "memory_slots",
        "Memory Type": "memory_type",
        "Max Memory": "max_memory",
        "Onboard Graphics": "onboard_graphics",
        "Onboard Audio Chipset": "onboard_audio_chipset",
        "Audio Channels": "audio_channels",
        "Expansion Slots": "expansion_slots",
        "Storage": "storage",
        "Rear Panel I/O": "rear_panel_io",
        "LAN Chipset": "lan_chipset",
        "LAN Speed": "lan_speed",
        "Dimensions": "dimensions",
        "Power Pin": "power_pin",
        "Form Factor": "form_factor",
        "Warranty": "warranty",
    }

    for table_key in table_data:
        target_xpath = f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]/td[@class="column2"]'
        try:
            td_element = WebDriverWait(web_driver, 10).until(
                EC.presence_of_element_located((By.XPATH, target_xpath))
            )
            extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()
        except:
            extract_text = None  # Field missing or timeout

        # Assign to corresponding attribute
        attr_name = key_attr_map.get(table_key)
        if attr_name:
            setattr(result, attr_name, extract_text)

        # Optional: print for debugging
        print(f"{table_key}: {extract_text}")

    return result
