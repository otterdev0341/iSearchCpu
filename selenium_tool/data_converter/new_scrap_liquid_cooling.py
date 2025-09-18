from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


def new_scrap_liquid_cooling() -> dict[str, str]:
    driver = webdriver.Chrome()
    driver.get(
        "https://ihavecpu.com/product/19133/liquid-cooler-(%E0%B8%8A%E0%B8%B8%E0%B8%94%E0%B8%99%E0%B9%89%E0%B8%B3%E0%B8%9B%E0%B8%B4%E0%B8%94)-id-cooling-fx-240-pro-black-(3y)"
    )

    WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.XPATH, "//tbody/tr"))
    )

    table_items = driver.find_elements(By.XPATH, "//tbody/tr")
    result = {}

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

    driver.quit()
    return result



