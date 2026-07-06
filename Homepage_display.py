from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://www.amazon.com/")
driver.maximize_window()
time.sleep(20)

# Today's deal click on homepage.
driver.find_element(By.XPATH, "//span[normalize-space()='Shoes under $50']").click()

# chrome close
driver.quit()
