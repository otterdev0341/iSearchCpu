import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from selenium_tool.dto.GpuDto import GpuDto
from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import (
    scrap_product_item_name,
    scrap_product_item_sku,
    scrap_product_item_price,
)


def scrap_gpu_info(web_driver: webdriver.Chrome, debug: bool = True) -> GpuDto:
    time.sleep(2)

    table_data = [
        "Brands", "GPU Series", "GPU Model", "Memory Size", "Bus Standards",
        "OpenGL", "CUDA® Cores", "Memory Interface", "Boost Clock", "Memory Clock",
        "Max Digital Resolution", "HDMI Port", "Display Port", "Power Connector",
        "Power Requirement", "Dimension", "Warranty"
    ]

    result = GpuDto()

    # Basic info
    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.category = "GPU"
    result.scrap_url = web_driver.current_url
    result.scrap_date = get_current_bangkok_time()

    # Map scraped table keys to DTO attributes
    key_attr_map = {
        "Brands": "brands",
        "GPU Series": "gpu_series",
        "GPU Model": "gpu_model",
        "Memory Size": "memory_size",
        "Bus Standards": "bus_standards",
        "OpenGL": "open_gl",
        "CUDA® Cores": "cuda_cores",
        "Memory Interface": "memory_interface",
        "Boost Clock": "boost_clock",
        "Memory Clock": "memory_clock",
        "Max Digital Resolution": "max_digital_resolution",
        "HDMI Port": "hdmi_ports",
        "Display Port": "display_port",
        "Power Connector": "power_connector",
        "Power Requirement": "power_requirement",
        "Dimension": "dimensions",
        "Warranty": "warranty",
    }

    for table_key in table_data:
        target_xpath = (
            f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]'
            f'/td[@class="column2"]'
        )
        try:
            td_element = WebDriverWait(web_driver, 10).until(
                EC.presence_of_element_located((By.XPATH, target_xpath))
            )
            extract_text = web_driver.execute_script(
                "return arguments[0].innerText;", td_element
            ).strip()
        except:
            extract_text = None  # default if not found

        attr_name = key_attr_map.get(table_key)
        if attr_name:
            setattr(result, attr_name, extract_text)

        if debug:
            print(f"{table_key}: {extract_text}")

    return result
