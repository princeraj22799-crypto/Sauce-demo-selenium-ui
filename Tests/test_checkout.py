import time
import pytest
from selenium.common import NoAlertPresentException
from selenium.webdriver.common.by import By
from Pages.cart_page import cart_page
from Pages.checkout_page import checkout_page
from Pages.inventory_page import Inventory_page
from Tests.test_login import users
from conftest import driver, login_user
from utilities.helpers import load_test_data, take_screenshot, load_info_data


info = load_info_data()
user = load_test_data()[0]
@pytest.mark.smoke
def test_add_cart(driver, login_user):
    driver = login_user("standard_user", "secret_sauce")
    inventory = Inventory_page(driver)
    inventory.add_to_cart()
    inventory.click_checkout()
    assert driver.current_url.endswith("/cart.html")

@pytest.mark.logout
def test_logout(driver,login_user):
    driver.implicitly_wait(10)
    driver = login_user("standard_user", "secret_sauce")
    inventory = Inventory_page(driver)
    inventory.log_out()
    assert driver.current_url == "https://www.saucedemo.com/"


@pytest.mark.loop
def test_loop_login_logout(driver, login_user):
    driver.implicitly_wait(10)
    i = 10
    while i>0:
        driver = login_user("standard_user", "secret_sauce")
        inventory = Inventory_page(driver)
        try:
            alert = driver.switch_to.alert
            alert.accept()
            print("Alert detected and accepted.")
        except NoAlertPresentException:
            print("No alert present.")

        inventory.log_out()
        i = i-1


@pytest.mark.regression
@pytest.mark.parametrize("inf",info)
def test_order(driver, login_user, inf):
    driver = login_user(user["username"], user["password"])
    inventory = Inventory_page(driver)
    inventory.add_to_cart()
    inventory.click_checkout()
    cart = cart_page(driver)
    cart.click_checkout()
    chkout = checkout_page(driver)
    chkout.fill_info_data(inf["firstname"],inf["lastname"],inf["zipcode"])
    chkout.click_continue_button()
    assert driver.current_url.endswith("checkout-step-two.html")
    chkout.click_finish_button()
    assert driver.current_url.endswith("checkout-complete.html")
    assert chkout.check_thanks_msg() == "Thank you for your order!"














