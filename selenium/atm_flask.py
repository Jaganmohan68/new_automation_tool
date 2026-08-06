from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def run_test():
    driver = webdriver.Chrome() 
    driver.get("https://atm-flask.vercel.app/login")
    # time.sleep(10)

    driver.find_element(By.XPATH,'/html/body/div/form/input[1]').send_keys("jagan")
    driver.find_element(By.NAME,"userpassword").send_keys("1234")
    time.sleep(3)
    driver.find_element(By.CLASS_NAME,"btn").click()
    time.sleep(3)
    driver.find_element(By.XPATH,'/html/body/div[2]/div/div[2]/div[1]/a[1]/button').click()
    amt=driver.find_element(By.XPATH,'/html/body/div[2]/div/form/input').send_keys("25000")
    print(amt)
    time.sleep(3)
    driver.find_element(By.XPATH,'/html/body/div[2]/div/form/button').click()
    
    

    



    
    input("enter to stop the automating....")
    driver.quit()
n=int(input("enter how many times want to test the website: "))
for i in range(n):
    print(f"{i+1}....")
    run_test()
