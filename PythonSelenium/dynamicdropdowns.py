import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
time.sleep(2)
driver.maximize_window()
time.sleep(2)

driver.find_element(By.ID, "autosuggest").send_keys("ind")
time.sleep(2)
countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(countries))
for country in countries:
    if country.text=='India':
        country.click()
        break
time.sleep(2)

assert driver.find_element(By.ID, "autosuggest").get_attribute("value")== "India"