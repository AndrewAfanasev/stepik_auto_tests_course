from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

link = ("https://suninjuly.github.io/selects1.html")

browser = webdriver.Chrome()
browser.get(link)

try:
    x_element = browser.find_element(By.ID, "num1")
    x = int(x_element.text)
    y_element = browser.find_element(By.ID, "num2")
    y = int(y_element.text)
    sum = x + y
    sum = str(sum)

    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value(sum)

    button = browser.find_element(By.CLASS_NAME, "btn-default")
    button.click()

finally:
    time.sleep(10)
    browser.quit()

