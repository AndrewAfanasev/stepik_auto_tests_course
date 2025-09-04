from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    input1 = browser.find_element(By.NAME,"firstname")
    input1.send_keys("Andrew")
    input2 = browser.find_element(By.NAME, "lastname")
    input2.send_keys("Afanasev")
    input3 = browser.find_element(By.NAME, "email")
    input3.send_keys("Afanasev_andrew@mail.ru")


    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, 'requirements.txt')
    load_file = browser.find_element(By.ID, "file")
    load_file.send_keys(file_path)

    button = browser.find_element(By.CLASS_NAME, "btn-primary")
    button.click()

finally:
    time.sleep(5)
    browser.quit()


