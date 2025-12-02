import base64

import pytest
from selenium import webdriver
import json
import os
from selenium.webdriver.chrome.options import Options
import allure
from pytest_html import extras as html_extras, extras

from Pages.login_page import Login_Page


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new]")  # New headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def login_user(driver, config):
    def _login(username, password):
        base_url = config[config["env"]]["base_url"]
        driver.get(base_url)

        login = Login_Page(driver)
        login.login_dash(username, password)

        return driver
    return _login

@pytest.fixture(scope="session")
def config():
    base_path = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_path, "config.json")

    with open(file_path) as f:
        return json.load(f)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Only capture screenshot on failure (test phase = call)
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            png_bytes = driver.get_screenshot_as_png()
            # ==== Attach to Allure ====
            allure.attach(
                png_bytes,
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG
            )

            # === Attach to HTML Report ===
            base64_png = base64.b64encode(png_bytes).decode()

            extra = getattr(report, "extra", [])
            extra.append(extras.png(base64_png, "failure_screenshot"))
            report.extra = extra