import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from selenium_tool.utility.date_time_helper import price_extract_to_float


def scrap_product_item_name(web_driver: webdriver.Chrome) -> str:
    target_xpath = '//div[span[normalize-space(text())="แบรนด์:"]]/span[normalize-space(text())="แบรนด์:"]/following-sibling::span[1]'
    td_element = WebDriverWait(web_driver,  20).until(
        EC.presence_of_element_located((By.XPATH, target_xpath))
    )
    extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()
    return extract_text

# this will use with อุปกรณ์เสริม, เกมมิ่งเกียร์, ซอฟแวร์ because un structured data, can scrap only name price
def scrap_other_category_info(web_driver: webdriver.Chrome) -> str:
    target_xpath = '//h1[@class="sc-96a18268-0 kqEhIu"]'
    td_element = WebDriverWait(web_driver, 20).until(
        EC.presence_of_element_located((By.XPATH, target_xpath))
    )
    extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()
    return extract_text

def scrap_product_item_sku(web_driver: webdriver.Chrome) -> str:
    target_xpath = '//div[span[normalize-space(text())="รหัสสินค้า:"]]/span[normalize-space(text())="รหัสสินค้า:"]/following-sibling::span[1]'
    td_element = WebDriverWait(web_driver,  20).until(
        EC.presence_of_element_located((By.XPATH, target_xpath))
    )
    extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()
    return extract_text

def scrap_product_item_price(web_driver: webdriver.Chrome) -> float:
    target_xpath = '//div[h3]/h3/span'
    td_element = WebDriverWait(web_driver,  20).until(
        EC.presence_of_element_located((By.XPATH, target_xpath))
    )
    extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()
    amount: float = price_extract_to_float(extract_text)
    return amount

