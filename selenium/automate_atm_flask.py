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
n=int(input("enter how many times want to automate this appilcation: "))
count=0
for i in range(n):
    print(f"{i+1}...")
    count+=1
    auto_atm_flask()
print(count)

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# def auto_atm_flask():
#     driver = webdriver.Chrome()
#     wait = WebDriverWait(driver, 10)
#     base_url = "https://atm-flask.vercel.app"

#     def register(username, password):
#         driver.get(base_url + "/reg")
#         # TODO: replace with real locators (prefer By.NAME or By.ID over XPath)
#         wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/form/input[1]'))).send_keys(username)
#         driver.find_element(By.NAME, "userpassword").send_keys(password)
#         driver.find_element(By.CLASS_NAME, "btn").click()
#         time.sleep(2)

#     def login(username, password):
#         driver.get(base_url + "/login")
#         wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/form/input[1]'))).send_keys(username)
#         driver.find_element(By.NAME, "userpassword").send_keys(password)
#         driver.find_element(By.CLASS_NAME, "btn").click()
#         time.sleep(2)

#     def deposit(amount):
#         # TODO: confirm real locator for Deposit button on dashboard
#         wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div[2]/div[1]/a[1]/button'))).click()
#         wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[2]/div/form/input'))).send_keys(str(amount))
#         driver.find_element(By.XPATH, '/html/body/div[2]/div/form/button').click()
#         time.sleep(2)

#     def withdraw(amount):
#         # TODO: confirm real locator for Withdraw button on dashboard
#         wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div[2]/div[1]/a[2]/button'))).click()
#         wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[2]/div/form/input'))).send_keys(str(amount))
#         driver.find_element(By.XPATH, '/html/body/div[2]/div/form/button').click()
#         time.sleep(2)

#     def check_balance():
#         # TODO: replace with real locator for the balance display element
#         balance_element = wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/div[2]/a[3]/button')))
#         print("Current balance:", balance_element.text)
#         return balance_element.text

#     def logout():
#         # TODO: confirm real locator for logout link/button
#         wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Logout"))).click()
#         time.sleep(2)

#     try:
#         login("jagan", "1234")
        
#         # --- DEBUG HELPER ---
#         # Uncomment these 2 lines the first time you run this to inspect the
#         # real dashboard HTML/locators before trusting deposit()/withdraw()/etc.
#         print(driver.page_source)
#         input("Dashboard loaded. Inspect it now, then press Enter to continue...")

#         deposit(25000)
#         check_balance()
#         withdraw(5000)
#         check_balance()
#         logout()
#     finally:
#         driver.quit()


# if __name__ == "__main__":
#     n = int(input("enter how many times want to automate this application: "))
#     count = 0
#     for i in range(n):
#         print(f"{i + 1}...")
#         auto_atm_flask()
#         count += 1
#     print(count)


  