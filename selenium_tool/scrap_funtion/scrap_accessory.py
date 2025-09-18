from selenium_tool.dto.AccessoryDto import AccessoryDto
from selenium_tool.dto.MonitorDisplayDto import MonitorDisplayDto
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time
from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import scrap_other_category_info, scrap_product_item_sku, scrap_product_item_price, scrap_product_item_name


def scrap_accessory_info(web_driver: webdriver.Chrome) -> AccessoryDto:
    time.sleep(2)
    result = AccessoryDto()

    result.product_name = scrap_other_category_info(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.product_brand = scrap_product_item_name(web_driver)
    result.scrap_url = web_driver.current_url
    result.category = "Accessory"
    result.scrap_date = get_current_bangkok_time()

    return result


