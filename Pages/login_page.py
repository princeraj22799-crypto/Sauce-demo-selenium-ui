from selenium.webdriver.common.by import By
from utilities.custom_waits import Waits

class Login_Page:

    Username = (By.ID, "user-name")
    Password = (By.ID, "password")
    Login_btn = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def login_dash(self, username, password):
        self.wait.wait_for_visibility(self.Username).send_keys(username)
        self.wait.wait_for_visibility(self.Password).send_keys(password)
        self.wait.wait_and_click(self.Login_btn)




