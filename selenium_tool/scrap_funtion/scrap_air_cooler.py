from selenium_tool.dto.AirCoolerDto import AirCoolerDto
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time
from selenium_tool.utility.date_time_helper import get_current_bangkok_time
from selenium_tool.scrap_funtion.scrap_common_info import scrap_product_item_name, scrap_product_item_sku, scrap_product_item_price

def scrap_air_cooler_info(web_driver: webdriver.Chrome) -> AirCoolerDto:
    time.sleep(2)
    table_data: list[str] = ["Brands", "Model", "CPU Socket", "Dimensions", "Heatpipes Quantity and Material",
                             "Fan Dimensions", "Fan Quantity",
                             "Fan Speed", "Fan Airflow", "Fan Pressure", "Fan Noise Level", "Fan Power Connector",
                             "LED Lighting", "Cooler Type", "Warranty"]
    result = AirCoolerDto()
    result.product_name = scrap_product_item_name(web_driver)
    result.product_sku = scrap_product_item_sku(web_driver)
    result.product_price = scrap_product_item_price(web_driver)
    result.scrap_url = web_driver.current_url
    result.category = "Air Cooler"
    result.scrap_date = get_current_bangkok_time()

    for table_key in table_data:
        target_xpath = f'//tr[td[@class="column1" and normalize-space(text())="{table_key}"]]/td[@class="column2"]'
        td_element = WebDriverWait(web_driver, 20).until(
            EC.presence_of_element_located((By.XPATH, target_xpath))
        )
        extract_text = web_driver.execute_script("return arguments[0].innerText;", td_element).strip()

        if table_key == "Brands":
            result.brands = extract_text
        elif table_key == "Model":
            result.model = extract_text
        elif table_key == "CPU Socket":
            result.cpu_socket = extract_text
        elif table_key == "Dimensions":
            result.dimensions = extract_text
        elif table_key == "Heatpipes Quantity and Material":
            result.heatpipes_quantity_and_material = extract_text
        elif table_key == "Fan Dimensions":
            result.fan_dimensions = extract_text
        elif table_key == "Fan Quantity":
            result.fan_quantity = extract_text
        elif table_key == "Fan Speed":
            result.fan_speed = extract_text
        elif table_key == "Fan Airflow":
            result.fan_air_flow = extract_text
        elif table_key == "Fan Pressure":
            result.fan_pressure = extract_text
        elif table_key == "Fan Noise Level":
            result.fan_noise_level = extract_text
        elif table_key == "Fan Power Connector":
            result.fan_power_connector = extract_text
        elif table_key == "LED Lighting":
            result.led_lighting = extract_text
        elif table_key == "Cooler Type":
            result.cooler_type = extract_text
        elif table_key == "Warranty":
            result.warranty = extract_text
    return result

