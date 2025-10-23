import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/angularpractice/")
time.sleep(2)
driver.maximize_window()
time.sleep(2)

dropdown = Select(driver.find_element(By.ID, 'exampleFormControlSelect1'))
dropdown.select_by_index(1)
dropdown.select_by_visible_text("Female")
#dropdown.select_by_value()
time.sleep(2)