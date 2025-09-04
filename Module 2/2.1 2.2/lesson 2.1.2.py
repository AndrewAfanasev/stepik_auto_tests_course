from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math


def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = ("http://suninjuly.github.io/get_attribute.html")
    browser = webdriver.Chrome()
    browser.get(link)

    options1 = browser.find_element(By.ID, "treasure")
    chest = options1.get_attribute("valuex")
    x = calc(chest)

    input1 = browser.find_element(By.ID, "answer")
    input1.send_keys(x)
    option2 = browser.find_element(By.ID, "robotCheckbox")
    option2.click()
    option3 = browser.find_element(By.ID, "robotsRule")
    option3.click()
    button = browser.find_element(By.CLASS_NAME, "btn-default")
    button.click()

finally:
    time.sleep(30)
    browser.quit()
