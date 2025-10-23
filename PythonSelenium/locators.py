import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/angularpractice/")
time.sleep(2)
driver.maximize_window()
time.sleep(2)
driver.find_element(By.NAME, "email").send_keys("abc")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
driver.find_element(By.ID, "exampleCheck1").click()

driver.find_element(By.XPATH, "//input[@name='name']").send_keys("Rahul")
driver.find_element(By.CLASS_NAME, "btn-success").click()

message= driver.find_element(By.CLASS_NAME, "alert-success").text

assert "Success" in message

driver.find_element(By.CSS_SELECTOR, "input[value='option1']").click()

driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("Hello again")
time.sleep(2)
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()
time.sleep(2)
