from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time

def run_fake_ecommerce():

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.maximize_window()
    # Login--
    def login(username, password):
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "login-button").click()
        time.sleep(4)

    # check login error (wrong credintials)
    def check_login_error():
        try:
            error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
            print("Login error:", error.text)
            return error.text
        except:
            print("No login error found")
            return None


    # SORT PRODUCTS--
    def sort_products(option_value):
        # option_value: "az", "za", "lohi", "hilo"
        sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
        sort_dropdown.select_by_value(option_value)
        time.sleep(4)


    # GET ALL PRODUCT NAMES & PRICES
    def get_all_products():
        names = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        for n, p in zip(names, prices):
            print(n.text, "-", p.text)


    # ---------- ADD SPECIFIC PRODUCT TO CART ----------
    def add_to_cart(product_id_suffix):
        # e.g. "sauce-labs-backpack"
        driver.find_element(By.ID, f"add-to-cart-{product_id_suffix}").click()
        time.sleep(4)


    # ---------- REMOVE SPECIFIC PRODUCT FROM CART ----------
    def remove_from_cart(product_id_suffix):
        driver.find_element(By.ID, f"remove-{product_id_suffix}").click()
        time.sleep(4)


    # ---------- ADD ALL PRODUCTS TO CART (generic, no hardcoded ids) ----------
    def add_all_products_to_cart():
        buttons = driver.find_elements(By.XPATH, "//button[text()='Add to cart']")
        for btn in buttons:
            btn.click()
            time.sleep(4)


    # ---------- CHECK CART BADGE COUNT ----------
    def get_cart_count():
        try:
            badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
            print("Items in cart:", badge.text)
            return badge.text
        except:
            print("Cart is empty")
            return "0"


    # ---------- GO TO CART ----------
    def go_to_cart():
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        time.sleep(4)


    # ---------- REMOVE ITEM FROM CART PAGE ----------
    def remove_item_in_cart_page():
        remove_buttons = driver.find_elements(By.XPATH, "//button[text()='Remove']")
        if remove_buttons:
            remove_buttons[0].click()
            time.sleep(4)


    # ---------- CHECKOUT FLOW ----------
    def checkout(first_name, last_name, postal_code):
        driver.find_element(By.ID, "checkout").click()
        time.sleep(4)

        driver.find_element(By.ID, "first-name").send_keys(first_name)
        driver.find_element(By.ID, "last-name").send_keys(last_name)
        driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        driver.find_element(By.ID, "continue").click()
        time.sleep(4)

        # Overview page - get summary info
        summary_total = driver.find_element(By.CLASS_NAME, "summary_total_label")
        print("Order total:", summary_total.text)

        driver.find_element(By.ID, "finish").click()
        time.sleep(4)

        # Confirmation
        complete_header = driver.find_element(By.CLASS_NAME, "complete-header")
        print("Confirmation:", complete_header.text)


    # ---------- BACK TO PRODUCTS (from confirmation page) ----------
    def back_to_products():
        driver.find_element(By.ID, "back-to-products").click()
        time.sleep(4)


    # ---------- OPEN SIDE MENU ----------
    def open_menu():
        driver.find_element(By.ID, "react-burger-menu-btn").click()
        time.sleep(4)


    # ---------- CLOSE SIDE MENU ----------
    def close_menu():
        driver.find_element(By.ID, "react-burger-cross-btn").click()
        time.sleep(4)


    # ---------- RESET APP STATE (clears cart via menu) ----------
    def reset_app_state():
        open_menu()
        driver.find_element(By.ID, "reset_sidebar_link").click()
        close_menu()


    # ---------- LOGOUT ----------
    def logout():
        open_menu()
        driver.find_element(By.ID, "logout_sidebar_link").click()
        time.sleep(4)


    # ---------- VIEW SINGLE PRODUCT DETAILS ----------
    def open_first_product():
        driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].click()
        time.sleep(4)
        title = driver.find_element(By.CLASS_NAME, "inventory_details_name")
        desc = driver.find_element(By.CLASS_NAME, "inventory_details_desc")
        price = driver.find_element(By.CLASS_NAME, "inventory_details_price")
        print("Product:", title.text)
        print("Description:", desc.text)
        print("Price:", price.text)


    if __name__ == "__main__":
        # Valid credentials for this demo site (standard_user / secret_sauce)
        login("standard_user", "secret_sauce")
        check_login_error()   # will print "No login error found" for valid login

        sort_products("lohi")          # sort price low to high
        get_all_products()

        open_first_product()
        driver.back()
        time.sleep(4)

        add_to_cart("sauce-labs-backpack")
        add_to_cart("sauce-labs-bike-light")
        get_cart_count()

        go_to_cart()
        remove_item_in_cart_page()
        time.sleep(4)

        driver.find_element(By.ID, "continue-shopping").click()
        time.sleep(4)

        add_to_cart("sauce-labs-bolt-t-shirt")
        go_to_cart()

        checkout("Jagan", "Mohan", "520001")
        back_to_products()

        reset_app_state()
        logout()

        driver.quit()

n=int(input("enter number of times want to automate: "))
count=0
for i in range(n):
    print(f"{i+1}...")
    count+=1
    run_fake_ecommerce()
print("The count is...:",count)
    
