import pytest
from selenium.webdriver.common.by import By
from Pages.login_page import Login_Page
from utilities.helpers import load_test_data, take_screenshot


users = load_test_data()

@pytest.mark.smoke
@pytest.mark.parametrize("user", users)
def test_login(driver, login_user, user):

    login_user(user["username"], user["password"])
    if user["type"] == "valid":
        # Validate successful login
        assert driver.current_url.endswith("/inventory.html")
    else:
        # Validate login failure
        error = driver.find_element(By.CSS_SELECTOR, ".error-message-container")
        assert error.is_displayed()


