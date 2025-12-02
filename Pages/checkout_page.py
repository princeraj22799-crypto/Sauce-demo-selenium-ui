from selenium.webdriver.common.by import By
from utilities.custom_waits import Waits


class checkout_page():
    first_name = (By.ID,"first-name")
    last_name = (By.ID,"last-name")
    zip_code = (By.ID,"postal-code")
    contunue_btn = (By.ID,"continue")
    finish_btm = (By.ID, "finish")
    thnks_msg = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def fill_info_data(self, first, last, zip):
        self.wait.wait_for_visibility(self.first_name).send_keys(first)
        self.wait.wait_for_visibility(self.last_name).send_keys(last)
        self.wait.wait_for_visibility(self.zip_code).send_keys(zip)

    def click_continue_button(self):
        self.wait.wait_and_click(self.contunue_btn)

    def click_finish_button(self):
        self.wait.wait_and_click(self.finish_btm)

    def check_thanks_msg(self):
        msg = self.wait.wait_for_visibility(self.thnks_msg)
        return msg.text


