from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://www.google.com/search?q=youtube.com+ms+dhoni+innings&rlz=1C1ONGR_enIN1196IN1196&oq=youtube.com+ms+dhoni+innings&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQIRifBTIHCAIQIRifBTIHCAMQIRifBTIHCAQQIRifBTIHCAUQIRifBTIHCAYQIRifBTIHCAcQIRifBTIHCAgQIRifBTIHCAkQIRifBdIBCTEwNzk4ajFqN6gCALACAA&sourceid=chrome&source=chrome.ob&ie=UTF-8")
links=driver.find_elements(By.TAG_NAME,"a")
time.sleep(10)
input("enter to close the window..")
for i in links:
    print(i.text)


driver.quit()