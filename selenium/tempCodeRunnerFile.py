from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Inicializar Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 1. Abrir portal
driver.get("https://www.datos.gov.co/")

# 2. Buscar "población"
search_box = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Buscar']")
search_box.send_keys("población")
search_box.send_keys(Keys.RETURN)

# 3. Esperar a que aparezca el primer resultado
wait = WebDriverWait(driver, 100)
first_result = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.browse2-result a"))
)
first_result.click()

# 4. Esperar botón Exportar y hacer clic
export_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "a.btn.btn-primary.export"))
)
export_button.click()

time.sleep(5)  # espera para ver la ventana de exportar
driver.quit()
