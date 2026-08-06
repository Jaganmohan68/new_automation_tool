from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def run_test():
    driver=webdriver.Chrome()
    driver.get("https://testautomationpractice.blogspot.com")
    driver.maximize_window()

    input_field=driver.find_element(By.NAME,'input1')
    input_field.send_keys("JAGAN MOHAN")
    print("it is displayed",input_field.is_displayed())

    time.sleep(4) # In seconds...

    radio=driver.find_element(By.XPATH,'//*[@id="male"]')
    radio.click()
    print("is_enebled...",radio.is_enabled())
    print("is_selected...",radio.is_selected())         



    time.sleep(4) # In seconds...


    driver.quit()
run_test()