from selenium import webdriver
from selenium.webdriver.common.by import By

# for double click actions..
from selenium.webdriver.common.action_chains import ActionChains

import time

def run_test():
    driver = webdriver.Chrome() 
    # # website...1
    # driver.get("https://duckduckgo.com")
    # driver.maximize_window()
    # time.sleep(1)

    # # website...2
    # driver.get("https://www.youtube.com/sonytv")
    # driver.maximize_window()
    # time.sleep(5)
    # driver.forward() # navigating pages..

    # # website...3
    # driver.get("https://www.google.com")
    # driver.maximize_window()
    # # driver.back() #navigating pages..
    # search_box = driver.find_element(By.NAME, "q")
    # search_box.send_keys("stencil_cutart")
    # search_box.submit()

    # # input("enter to close the web...")
    # time.sleep(10)

    '''using w3school and copy one of the button(radio button with inspect..)'''
    # driver.get("https://www.w3schools.com/html/html_form_input_types.asp")
    # driver.find_element(By.XPATH,'//*[@id="css"]').click()
    # time.sleep(4)

    # driver.get("https://www.w3schools.com/html/html_form_input_types.asp")
    # driver.find_element(By.XPATH,'//*[@id="vehicle2"]').click()
    # time.sleep(5) 

    # driver.get("https://testautomationpractice.blogspot.com/")
    # driver.find_element(By.ID,"alertBtn").click()
    # driver.switch_to.alert.accept()

    # time.sleep(5)

    # driver.get("https://testautomationpractice.blogspot.com/")
    # driver.find_element(By.ID,"alertBtn").click()
    # driver.switch_to.alert.dismiss()

    # time.sleep(5)
    
    # driver.get("https://testautomationpractice.blogspot.com/")
    # file=driver.find_element(By.XPATH,'//*[@id="singleFileInput"]')
    # file.send_keys("C:/Users/JAGAN MOHAN/Downloads/Automation_testing/Locust_JMeter_POSTMAN.docx")
    # # print(file)
    # time.sleep(10)

    ''' filling forms'''

    driver.get("https://testautomationpractice.blogspot.com/")
    # file=driver.find_element(By.NAME,"input1")
    # file.send_keys("Jagan Mohan Rao")
    # sub=driver.find_element(By.XPATH,'//*[@id="btn1"]')
    # sub.click()

    # driver.get("https://testautomationpractice.blogspot.com/")
    # file=driver.find_element(By.NAME,"input2")
    # file.send_keys("MCA")
    # sub=driver.find_element(By.XPATH,'//*[@id="btn2"]')
    # sub.click()

    # driver.get("https://testautomationpractice.blogspot.com/")
    # file=driver.find_element(By.NAME,"input3")
    # file.send_keys("Vijayawada")
    # sub=driver.find_element(By.XPATH,'//*[@id="btn3"]')
    # sub.click()
    # time.sleep(10)

    ''' double click action.... '''
    ele= driver.find_element(By.XPATH,'//*[@id="HTML10"]/div[1]/button')
    actions= ActionChains(driver)
    actions.double_click(ele).perform() # for double click action
    time.sleep(4)
    actions.context_click(ele).perform() # for right clickaction

    input("enter to stop the automating....")
    driver.quit()

n=int(input("enter how many wants to test the web : "))
for i in range(n):
    print(f"{i+1}..") 
    run_test()