import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.get("https://rahulshettyacademy.com/client/")
time.sleep(2)
driver.maximize_window()
time.sleep(2)
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("taywadeanuja@gmail.com")
driver.find_element(By.XPATH, "//form/div[2]/input").send_keys("Hello123")
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello123")
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()
