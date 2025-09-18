from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium import webdriver
import time
from pydantic import BaseModel
from selenium.webdriver.support import expected_conditions as EC
from csv_tool.write_csv import write_csv
from csv_tool.write_csv_parse_list_dict import write_csv_parse_list_dict
from selenium_tool.scrap_funtion.control_flow.control_flow import check_pages_to_traverse, check_current_page, \
    get_all_item_of_current_page, go_to_page_number, get_all_categorise_elements
from selenium_tool.scrap_funtion.scrap_case import scrap_case_info
from selenium_tool.scrap_funtion.scrap_case_fan import scrap_case_fan_info
from selenium_tool.scrap_funtion.scrap_keyboard import scrap_keyboard_info
from selenium_tool.scrap_funtion.scrap_liquid_cooler import scrap_liquid_cooler_info
from selenium_tool.scrap_funtion.scrap_monitor_display import scrap_monitor_display_info


def collect_all_display_monitor():
    # initialize web driver
    web_driver: webdriver.Chrome = webdriver.Chrome()
    web_driver.get("https://ihavecpu.com/diy")

    web_driver.maximize_window()

    # click mainboard category
    time.sleep(3)
    categories_elements: list[WebElement] = get_all_categorise_elements(web_driver)
    time.sleep(3)
    for category_element in categories_elements:
        print("Category found:", category_element.text.strip().lower())
        if category_element.text.strip().lower() == "จอมอนิเตอร์":
            category_element.click()
            break

    # Handle cookie banner if exists
    try:
        cookie_btn = WebDriverWait(web_driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".cookieNotice_actions___UdYV button"))
        )
        cookie_btn.click()
    except:
        pass
    # Find all pages
    # waiting page re-render
    time.sleep(5)
    pages_to_traverse = check_pages_to_traverse(web_driver)
    print("Total pages to traverse:", pages_to_traverse)
    current_page: int = check_current_page(web_driver)

    collected_data: list[dict[str,str]] = []

    while current_page <= pages_to_traverse:
        print(f"Scraping page {current_page} / {pages_to_traverse}...")

        # Get all product links on current page
        product_links: list[str] = get_all_item_of_current_page(web_driver)
        print(f"Found {len(product_links)} products on current page.")
        for link in product_links:
            print("Opening product:", link)
            main_window = web_driver.current_window_handle
            print("Windows:", web_driver.window_handles)
            # Open product in new tab
            web_driver.execute_script("window.open(arguments[0]);", link)
            time.sleep(1)

            # Switch to new tab
            new_window = [w for w in web_driver.window_handles if w != main_window][0]
            web_driver.switch_to.window(new_window)

            # Scrape product data
            try:
                temp_data = scrap_monitor_display_info(web_driver)
                collected_data.append(temp_data)
            except Exception as e:
                print(f"Failed to scrape {link}: {e}")

            # Close tab and switch back
            web_driver.close()
            web_driver.switch_to.window(main_window)
            time.sleep(0.5)

        # Navigate to next page if exists
        if current_page < pages_to_traverse:
            go_to_page_number(web_driver, current_page + 1)
            current_page += 1
            time.sleep(3)
        else:
            break
    web_driver.close()
    # After all pages collected
    print(f"Total collected items: {len(collected_data)}")
    print("Start writing to CSV file...")
    time.sleep(2)
    write_csv_parse_list_dict(collected_data, "monitor", True)