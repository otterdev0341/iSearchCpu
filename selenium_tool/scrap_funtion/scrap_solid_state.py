from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import re
import time

from selenium_tool.dto.SolidStateDto import SolidStateDto
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price
from selenium_tool.utility.date_time_helper import get_current_bangkok_time



def scrap_solid_state_info(web_driver: webdriver.Chrome) -> SolidStateDto:
    time.sleep(2)
    table_data: list[str] = ["Brand", "Form Factor","Capacity", "Interface", "Read Speed", "Write Speed", "Warranty"]

    result = SolidStateDto()

    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.scrap_url = web_driver.current_url
    result.category = "RAM"
    result.scrap_date = get_current_bangkok_time()

    for table_key in table_data:
        target_xpath = f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]/td[@class="column2"]'
        td_element = WebDriverWait(web_driver, 20).until(
            EC.presence_of_element_located((By.XPATH, target_xpath))
        )
        extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()

        if table_key == "Brand":
            result.brand = extract_text
        elif table_key == "Form Factor":
            result.from_factor = extract_text
        elif table_key == "Capacity":
            result.capacity = extract_text
        elif table_key == "Interface":
            result.interface = extract_text
        elif table_key == "Read Speed":
            result.read_speed = extract_text
        elif table_key == "Write Speed":
            result.write_speed = extract_text
        elif table_key == "Warranty":
            result.warranty = extract_text
    return result





