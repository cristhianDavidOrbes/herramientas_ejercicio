import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


download_dir = os.getcwd()

chrome_options = Options()
prefs = {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)


driver.get("https://www.datos.gov.co/")
time.sleep(3)


search_box = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Buscar']")
search_box.send_keys("Población Estudiantil")
search_box.send_keys(Keys.RETURN)


first_result = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "a.result-header"))
)
first_result.click()
time.sleep(5)


export_button = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-export"))
)
export_button.click()
time.sleep(2)

# 5. Seleccionar CSV
csv_option = driver.find_element(By.XPATH, "//a[contains(text(),'CSV')]")
csv_option.click()

print(f"✅ Dataset descargado en {download_dir}")

time.sleep(10)  
driver.quit()
