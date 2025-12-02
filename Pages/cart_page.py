from selenium.webdriver.common.by import By
from utilities.custom_waits import Waits


class cart_page():

    ch_out = (By.ID,"checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def click_checkout(self):
        self.wait.wait_and_click(self.ch_out)


