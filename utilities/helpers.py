import json
import time
import os

def load_test_data():
    # Project root path
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "data", "login_data.json")

    with open(file_path, "r") as file:
        data = json.load(file)

    return data["users"]

def load_info_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "data", "info_data.json")

    with open(file_path, "r") as file:
        data = json.load(file)

    return data["info"]

def take_screenshot(driver, name):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    driver.save_screenshot(f"screenshots/{name}_{timestamp}.png")