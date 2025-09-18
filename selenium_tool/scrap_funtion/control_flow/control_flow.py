from typing import List

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
import time
import re
import math
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from csv_tool.write_csv import write_csv
from selenium_tool.scrap_funtion.scrap_cpu import scrap_cpu_info


# find all categories
def get_all_categorise_elements(web_driver: webdriver.Chrome) -> List[WebElement]:
    case_list: list[WebElement] = []
    element_path_target = '//span[@class="product-diy-title" and normalize-space(text())]'
    case_elements = web_driver.find_elements(By.XPATH, element_path_target)
    time.sleep(2)
    for case_element in case_elements:
        extract_text = case_element.text
        if len(extract_text) > 0:
            case_list.append(case_element)

    return case_list

# find all item in current page
def get_all_item_of_current_page(web_driver) -> list[str]:
    target_xpath = '//div[contains(@class, "details")]//a[contains(@href, "/product/")]'
    WebDriverWait(web_driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, target_xpath))
    )
    elements = web_driver.find_elements(By.XPATH, target_xpath)
    return [el.get_attribute("href") for el in elements]

# check current page
def check_current_page(web_driver: webdriver.Chrome) -> int:
    target_xpath: str = '//li[a[@role="button" and @aria-current]]'
    current_page_element = web_driver.find_element(By.XPATH, target_xpath)
    current_page = int(current_page_element.text)
    return current_page

# param case 1st : Showing 1 - 12 of 125 Products
# param str as : Showing 1 - 12 of 69 Products
# thin extract total products and calculate how many pages
def get_total_pages(text: str, per_page: int = 12) -> int:
    # extract the last number in the string (total products)
    match = re.search(r'(\d+)\s*Products', text)
    if not match:
        raise ValueError("Could not find total products in text")

    total = int(match.group(1))
    # divide and round up
    return math.ceil(total / per_page)

# check how many pages that must be traverse
# this function should call once on every category
def check_pages_to_traverse(web_driver: webdriver.Chrome) -> int:
    target_xpath: str = '//span[contains(text(), "Showing")]'
    element = web_driver.find_element(By.XPATH, target_xpath)
    text = element.text
    total_page = get_total_pages(text,12)
    return total_page

# go to page number
def go_to_page_number(web_driver: webdriver.Chrome, page_number: int) -> None:
    target_xpath: str = f'//a[@role="button" and normalize-space(text())="{page_number}"]'
    element = web_driver.find_element(By.XPATH, target_xpath)
    element.click()
    time.sleep(5)



