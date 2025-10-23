import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(3)
expectedList = ['Cucumber - 1 Kg', 'Raspberry - 1/4 Kg', 'Strawberry - 1/4 Kg']
print(expectedList)
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
actualList= []
assert  len(results) > 0
#time.sleep(5)
for result in results:
    actualList.append(result.find_element(By.XPATH, "h4").text)
    result.find_element(By.XPATH, "div/button").click()
print(actualList)
driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
#time.sleep(2)
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
#time.sleep(3)
assert expectedList == actualList
sum=0
prices=driver.find_elements(By.XPATH, "//tr/td[5]/p")
for price in prices:
    sum=sum+int(price.text)
total = int(driver.find_element(By.CLASS_NAME, "totAmt").text)
assert sum==total



driver.find_element(By.XPATH, "//input[@class='promoCode']").send_keys("rahulshettyacademy")
#time.sleep(2)
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR, ".promoInfo").text)
totalAmount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
discountAmt = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
assert totalAmount > discountAmt

driver.find_element(By.XPATH, "//button[text()='Place Order']").click()





