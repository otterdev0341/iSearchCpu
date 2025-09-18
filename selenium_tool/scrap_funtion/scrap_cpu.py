import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium_tool.dto.CpuDto import CpuDto
import re

from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price


def scrap_cpu_info(web_driver: webdriver.Chrome) -> CpuDto:
    table_data = ["Brand", "Series","Processor Number", "Socket Type", "Cores/Threads",
                  "Base Frequency", "Max Turbo Frequency", "L2 Cache", "L3 Cache",
                  "Graphics Models", "64Bit Support","CPU Cooler", "Default TDP",
                  "Maximum Turbo Power", "Warranty"]

    result = CpuDto()

    # Basic info
    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.category = "CPU"
    result.scrap_url = web_driver.current_url
    result.scrap_date = get_current_bangkok_time()

    for table_key in table_data:
        target_xpath = f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]/td[@class="column2"]'
        try:
            target_element = WebDriverWait(web_driver, 10).until(
                EC.presence_of_element_located((By.XPATH, target_xpath))
            )
            extract_text = web_driver.execute_script("return arguments[0].innerText;", target_element).strip()
        except:
            extract_text = None  # Default if field missing or timeout

        if table_key == "Brand":
            result.brand = extract_text
        elif table_key == "Series":
            result.series = extract_text
        elif table_key == "Processor Number":
            result.processor_number = extract_text
        elif table_key == "Cores/Threads":
            result.cores_threads = extract_text
        elif table_key == "Base Frequency":
            result.base_frequency = extract_text
        elif table_key == "Max Turbo Frequency":
            result.max_turbo_frequency = extract_text
        elif table_key == "L2 Cache":
            result.l2_cache = extract_text
        elif table_key == "L3 Cache":
            result.l3_cache = extract_text
        elif table_key == "Graphics Models":
            result.graphics_models = extract_text
        elif table_key == "64Bit Support":
            result.architecture_64_support = extract_text
        elif table_key == "CPU Cooler":
            result.cpu_cooler = extract_text
        elif table_key == "Default TDP":
            result.default_tdp = extract_text
        elif table_key == "Maximum Turbo Power":
            result.maximum_turbo_power = extract_text
        elif table_key == "Warranty":
            result.warranty = extract_text

        print(f"{table_key}: {extract_text}")

    return result