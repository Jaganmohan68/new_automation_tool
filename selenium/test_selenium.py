
''' Basic selenium code for checking wheather the serch box working or not'''

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def run_test():
    driver = webdriver.Chrome() # it opens chrome browser
    driver.get("https://duckduckgo.com")
    # driver.get("https://www.google.com") # it navigates to url

    driver.maximize_window() # to maximize the window
    # driver.minimize_window() # to minimize the window
    
    #search_box = driver.find_element(By.NAME,"q") # it finds search input # for google website..
    # search_box = driver.find_element(By.NAME,"field-keywrods") # for amazon website
    search_box = driver.find_element(By.NAME, "q")
    # search_box.send_keys("craftora paper cutting art") # types into it
    # search_box.send_keys("google drive.com","amazon.com")
    search_box.send_keys("what is python")
    search_box.submit() # it submit the search


    time.sleep(3) # It holds the result of 10 sec..
    # time.sleep(30)
    # input("press enter to close the browser....") # it holds the result until we press the enter button on cmd
    driver.quit() # close the browser

n= int(input("how many times you want to test the program: "))
for i in range(n):
    print(f"{i+1} -- {i+1} time ")
    run_test()





