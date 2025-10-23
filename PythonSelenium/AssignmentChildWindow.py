import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.implicitly_wait(8)
driver.maximize_window()
driver.find_element(By.XPATH,"//div[@class='float-right']/a[1]").click()
windows = driver.window_handles

driver.switch_to.window(windows[1])

message = driver.find_element(By.XPATH, "//div[@class='col-md-8']/p[2]").text

message2 = message.split("with")[0].split("at")[1]
print(message2.strip())
driver.switch_to.window(windows[0])
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.ID, "username")))

driver.find_element(By.ID, "username").send_keys(message2)

driver.find_element(By.ID, "password").send_keys(message2)
time.sleep(3)
driver.find_element(By.ID, "signInBtn").click()
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger")))
print(driver.find_element(By.CSS_SELECTOR, ".alert-danger").text)

