import time
from xml.dom.xmlbuilder import Options

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait


chrome_options= webdriver.ChromeOptions()
#chrome_options.add_argument("headless")
chrome_options.add_argument("--ignore-certificate-errors")

driver = webdriver.Chrome(options=chrome_options)

driver.maximize_window()

driver.get("https://rahulshettyacademy.com/AutomationPractice")

driver.execute_script("window.scrollBy(0,700);")
driver.get_screenshot_as_file("screen.png")