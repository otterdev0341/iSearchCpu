from selenium_tool.dto.MonitorDisplayDto import MonitorDisplayDto
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time
from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price
from selenium_tool.utility.to_snake_case import to_snake_case


def scrap_monitor_display_info(web_driver: webdriver.Chrome) -> dict[str,str]:
    time.sleep(2)
    WebDriverWait(web_driver, 20).until(
        EC.presence_of_all_elements_located((By.XPATH, "//tbody/tr"))
    )
    # get all rows
    table_items = web_driver.find_elements(By.XPATH, "//tbody/tr")

    result: dict[str, str] = {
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
        value = item.find_element(By.XPATH, './td[@class="column2"]').text.strip()
        if len(key) == 1 or len(value) == 1 or key == '':
            continue

        result[to_snake_case(key.lower())] = value


    return result

