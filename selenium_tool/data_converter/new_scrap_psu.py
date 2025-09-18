from selenium import webdriver
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from collections import namedtuple
from selenium_tool.utility.to_snake_case import to_snake_case


def new_scrap_psu() -> dict[str, str]:
    driver = webdriver.Chrome()
    driver.get(
        "https://ihavecpu.com/product/4008/psu-(%E0%B8%AD%E0%B8%B8%E0%B8%9B%E0%B8%81%E0%B8%A3%E0%B8%93%E0%B9%8C%E0%B8%88%E0%B9%88%E0%B8%B2%E0%B8%A2%E0%B9%84%E0%B8%9F)-aerocool-united-power-600w-(80white)(3y)")

    # wait for table rows to load
    WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.XPATH, "//tbody/tr"))
    )
    # get all rows
    table_items = driver.find_elements(By.XPATH, "//tbody/tr")

    psu_data: dict[str, str] = {}

    for item in table_items:

        key = item.find_element(By.XPATH, './td[@class="column1"]').text.strip()
        value = item.find_element(By.XPATH, './td[@class="column2"]').text.strip()
        if len(key) == 1 or len(value) == 1 or key == '':
            continue

        psu_data[to_snake_case(key.lower())] = value

    driver.quit()
    return psu_data


result = new_scrap_psu()
for k, v in result.items():
    print(f"{k}: {v}")
