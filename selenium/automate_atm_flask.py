from selenium import webdriver
from selenium.webdriver.common.by import By
import time



# time.sleep(10)
def auto_atm_flask():

    driver = webdriver.Chrome()
    base_url ="https://atm-flask.vercel.app"

    def register(username, password):
        driver.get(base_url + "/reg")
        # TODo: confirm actual locators via Inspect on /reg page
        driver.find_element(By.XPATH, '/html/body/div/form/input[1]').send_keys(username)
        driver.find_element(By.NAME, "userpassword").send_keys(password)
        driver.find_element(By.CLASS_NAME, "btn").click()
        time.sleep(5)


    def login(username, password):
        driver.get(base_url + "/login")
        driver.find_element(By.XPATH, '/html/body/div/form/input[1]').send_keys(username)
        driver.find_element(By.NAME, "userpassword").send_keys(password)
        driver.find_element(By.CLASS_NAME, "btn").click()
        time.sleep(5)


    def deposit(amount):
        driver.find_element(By.XPATH, '/html/body/div[2]/div/div[2]/div[1]/a[1]/button').click()
        time.sleep(5)
        driver.find_element(By.XPATH, '/html/body/div[2]/div/form/input').send_keys(str(amount))
        driver.find_element(By.XPATH, '/html/body/div[2]/div/form/button').click()
        time.sleep(5)


    def withdraw(amount):
        # todo: confirm actual locator for the "Withdraw" button/link on dashboard
        driver.find_element(By.XPATH, '/html/body/div[2]/div/div[2]/div[1]/a[2]/button').click()
        time.sleep(5)
        driver.find_element(By.XPATH, '/html/body/div[2]/div/form/input').send_keys(str(amount))
        driver.find_element(By.XPATH, '/html/body/div[2]/div/form/button').click()
        time.sleep(5)


    def check_balance():
        # todo: confirm actual locator for balance display element
        balance_element = driver.find_element(By.XPATH, 'BALANCE_XPATH_HERE')
        print("Current balance:", balance_element.text)
        return balance_element.text


    def logout():
        # todo: confirm actual locator for logout button/link
        driver.find_element(By.LINK_TEXT, "Logout").click()
        time.sleep(5)

    # giving values...

    login("jagan","1234")
    deposit(25000)
    check_balance()
    withdraw(5000)
    check_balance()
    logout()

    driver.quit()
    input("click on enter to exit automate the page... ")
n=int(input("enter how many times want to automate this appilcation: "))
count=0
for i in range(n):
    print(f"{i+1}...")
    count+=1
    auto_atm_flask()
print(count)

