import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.implicitly_wait(8)
driver.maximize_window()
driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()

veggieList = driver.find_elements(By.XPATH, "//tbody/tr/td[1]")

browserSortedList = []
for item in veggieList:
    browserSortedList.append(item.text)

OriginalBrowserSortedList = browserSortedList.copy()

browserSortedList.sort()

assert browserSortedList == OriginalBrowserSortedList
