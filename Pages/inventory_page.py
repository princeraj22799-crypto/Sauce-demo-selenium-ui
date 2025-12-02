from selenium.webdriver.common.by import By
from utilities.custom_waits import Waits

class Inventory_page():
    first_product = (By.ID, "add-to-cart-sauce-labs-backpack")
    second_product = (By.ID, "add-to-cart-sauce-labs-bike-light")
    third_product = (By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)")
    checkout_btn  = (By.XPATH, "//a[@class = 'shopping_cart_link']")
    burger_menu_btn = (By.ID, "react-burger-menu-btn")
    logout_btn = (By.XPATH, "//a[@id = 'logout_sidebar_link']")


    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def add_to_cart(self):
        self.wait.wait_and_click(self.first_product)
        self.wait.wait_and_click(self.second_product)
        self.wait.wait_and_click(self.third_product)

    def click_checkout(self):
        self.wait.wait_and_click(self.checkout_btn)


    def log_out(self):
        self.wait.wait_and_click(self.burger_menu_btn)
        self.wait.wait_and_click(self.logout_btn)




