from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://www.amazon.com/")
driver.maximize_window()
time.sleep(10)

# Today's deal click on homepage.
driver.find_element(By.XPATH, "//a[@href='/gp/goldbox?ref_=nav_cs_gb']").click()

# chrome close
driver.quit()
