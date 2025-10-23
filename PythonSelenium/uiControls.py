import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
time.sleep(2)

checkBoxes = driver.find_elements(By.CSS_SELECTOR, "input[type=checkbox]")

for checkBox in checkBoxes:
    if checkBox.get_attribute("value") == "option2":
        checkBox.click()
        break

print(checkBox.is_selected())

radioButtons = driver.find_elements(By.CSS_SELECTOR, "input[type=radio]")

for radioButton in radioButtons:
    if radioButton.get_attribute("value") == "radio2":
        radioButton.click()
        assert radioButton.is_selected()
        time.sleep(2)
        break

#if radio button position is fixed
radioButtons[2].click()
assert radioButtons[2].is_selected()

assert driver.find_element(By.CSS_SELECTOR, "#displayed-text").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()

assert not driver.find_element(By.CSS_SELECTOR, "#displayed-text").is_displayed()
