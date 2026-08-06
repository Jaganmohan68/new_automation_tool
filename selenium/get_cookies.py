from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def get_cookies():
    driver=webdriver.Chrome()
    driver.get("http://www.google.com")
    driver.maximize_window()
    time.sleep(3)
    cookies= driver.get_cookies()
    count=0
    for i in cookies:
        count+=1
    print(count)
    driver.quit()

n=int(input("enter how many times you want to automate it...: "))
for i in range(n):
    if i+1 == 1:
        print(f"{i+1} time..")
    else:
        print(f"{i+1} times..")
    get_cookies()