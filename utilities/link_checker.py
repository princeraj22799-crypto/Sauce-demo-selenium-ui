import requests
from selenium.webdriver.common.by import By

def check_all_links(driver):
    links = driver.find_elements(By.TAG_NAME, "a")

    valid_links = 0
    broken_links = 0

    for link in links:
        url = link.get_attribute("href")

        if not url:
            continue  # skip empty links

        try:
            response = requests.head(url, timeout=5)
            status = response.status_code

            if status >= 400:
                print(f"❌ Broken: {url} (Status {status})")
                broken_links += 1
            else:
                print(f"✅ OK: {url}")
                valid_links += 1

        except Exception as e:
            print(f"⚠️ Error checking {url}: {e}")
            broken_links += 1

    print("\n==== SUMMARY ====")
    print(f"Working links: {valid_links}")
    print(f"Broken links: {broken_links}")

    # Return counts so test can assert
    return valid_links, broken_links
