from selenium import webdriver
from selenium.webdriver.common.by import By

# for advanced actions: double-click/right-click/hover/drag-drop
from selenium.webdriver.common.action_chains import ActionChains

import time

def run_test():

    driver=webdriver.Chrome()
    driver.get("https://testautomationpractice.blogspot.com")
    time.sleep(5)

    '''hover(move_to_element) '''
    hover=driver.find_element(By.XPATH,'//*[@id="HTML3"]/div[1]/div/button')
    action=ActionChains(driver)
    action.move_to_element(hover).perform()
    time.sleep(10)

    '''drag-drop(drag_and_drop)'''
    dragdrop=driver.find_element(By.XPATH,'//*[@id="draggable"]')
    target=driver.find_element(By.XPATH,'//*[@id="droppable"]')
    d_and_d=ActionChains(driver)
    d_and_d.drag_and_drop(dragdrop,target).perform()
    time.sleep(10)

    ''' Double-click(double_click)'''
    # double=driver.find_element(By.XPATH,'//*[@id="HTML10"]/div[1]/button')
    # double_click=ActionChains(driver)
    # double_click.double_click(double).perform()
    # time.sleep(10)

    ''' right-click'''
    # right=driver.find_element(By.XPATH,'//*[@id="HTML5"]/div[1]/button')
    # right_click=ActionChains(driver)
    # right_click.context_click(right).perform()
    # time.sleep(10)

    

    driver.quit()
run_test()