from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time

from selenium_tool.dto.LiquidCoolerDto import LiquidCoolerDto
from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.dto.HardDiskDto import HardDiskDto
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price





def scrap_liquid_cooler_info(web_driver: webdriver.Chrome) -> dict[str,str]:
    time.sleep(2)
    WebDriverWait(web_driver, 20).until(
        EC.presence_of_all_elements_located((By.XPATH, "//tbody/tr"))
    )

    table_items = web_driver.find_elements(By.XPATH, "//tbody/tr")
    result = {
        "product_name": scrap_product_item_name(web_driver),
        "product_price": scrap_product_item_price(web_driver),
        "product_sku": scrap_product_item_sku(web_driver),
        "scrap_url": web_driver.current_url,
        "category": "Keyboard",
        "scrap_date": get_current_bangkok_time(),
        "url": web_driver.current_url,
    }

    for item in table_items:
        key = item.find_element(By.XPATH, './td[@class="column1"]').text.strip()
        if len(key) == 1 or key == '':
            continue
        col2 = item.find_element(By.XPATH, './td[@class="column2"]')
        raw_text = col2.text.strip()

        # Normalize: split on newlines, strip, remove empties, join with comma
        values = [t.strip() for t in raw_text.split("\n") if t.strip()]
        value = ", ".join(values)

        result[key] = value


    return result

