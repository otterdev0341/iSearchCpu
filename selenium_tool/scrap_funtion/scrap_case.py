from selenium_tool.dto.CaseDto import CaseDto
from selenium_tool.dto.PsuDto import PSUDto
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price
from selenium_tool.utility.date_time_helper import get_current_bangkok_time


def scrap_case_info(web_driver: webdriver.Chrome) -> dict[str,str]:
    time.sleep(2)
    table_data: list[str] = [
        "Brand", "Model", "Form Factor", "Mainboard Support","VGA Support","CPU Cooler Support","Power Supply Support",
        "Front I/O", "Expansion Slots", "Drive Bays Support", "Fan Installment", "Fan Support", "Radiator Support",
        "Color", "Dimensions D x W x H", "Weight", "Warranty"
    ]

    result = CaseDto()
    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.scrap_url = web_driver.current_url
    result.category = "Case"
    result.scrap_date = get_current_bangkok_time()

    for table_key in table_data:
        target_xpath = f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]/td[@class="column2"]'
        td_element = WebDriverWait(web_driver, 20).until(
            EC.presence_of_element_located((By.XPATH, target_xpath))
        )
        extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()

        if table_key == "Brand":
            result.brand = extract_text
        elif table_key == "Model":
            result.model = extract_text
        elif table_key == "Form Factor":
            result.form_factor = extract_text
        elif table_key == "Mainboard Support":
            result.mainboard_support = extract_text
        elif table_key == "VGA Support":
            result.vga_support = extract_text
        elif table_key == "CPU Cooler Support":
            result.cpu_cooler_support = extract_text
        elif table_key == "Power Supply Support":
            result.power_supply_support = extract_text
        elif table_key == "Front I/O":
            result.front_io = extract_text
        elif table_key == "Expansion Slots":
            result.expansion_slots = extract_text
        elif table_key == "Drive Bays Support":
            result.drive_bays_support = extract_text
        elif table_key == "Fan Installment":
            result.fan_installment = extract_text
        elif table_key == "Fan Support":
            result.fan_support = extract_text
        elif table_key == "Radiator Support":
            result.radiator_support = extract_text
        elif table_key == "Color":
            result.color = extract_text
        elif table_key == "Dimensions D x W x H":
            result.dimensions_DWH = extract_text
        elif table_key == "Weight":
            result.weight = extract_text
        elif table_key == "Warranty":
            result.warranty = extract_text

    return result

