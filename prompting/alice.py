from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import Firefox, FirefoxOptions, ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from prompting.model import Model
from prompting.model import ModelMeta
import time
from random import randint
import pyperclip

WEB_INTERFACE_URL = "https://alice.yandex.ru/"
CHROMIUM_PATH = "/etc/profiles/per-user/julian/bin/chromium"
CHROME_WEBDRIVER_PATH = "./chromedriver"


class Alice(Model):

    def scroll_down(self, driver: Firefox) -> bool:
        actions = ActionChains(driver)
        try:
            scroll_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".StandaloneInput-ScrollButton")))
            scroll_button.click()
            time.sleep(randint(2, 6))
            actions.scroll_by_amount(0, 500).perform()
            return True
        except:
            return False

    def prompt(self, message: str) -> str | None:
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)

        response_text = None

        try:
            # Open the web interface
            driver.get(WEB_INTERFACE_URL)

            # Wait for the page to load (adjust time as needed)
            time.sleep(randint(2, 5))

            # Locate the input box (adjust the selector to match the web interface)
            # Update selector if necessary
            input_box = driver.find_element(
                By.CSS_SELECTOR, "textarea.AliceInput-Textarea")

            # Enter the prompt
            input_box.send_keys(message)
            input_box.send_keys(Keys.RETURN)  # Simulate pressing Enter

            # Wait for the response to load (adjust time as needed)
            time.sleep(randint(1, 4))

            copy_button = WebDriverWait(driver, 60).until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "div.AliceChat-Message:nth-child(2) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > menu:nth-child(1) > li:nth-child(1) > button:nth-child(1)")))
            self.scroll_down(driver)
            copy_button.click()

            time.sleep(randint(2, 5))

            # Get the copied content from clipboard
            response_text = pyperclip.paste()

        except:
            print(f"Failed to query: {message}")
        finally:
            # Close the browser
            driver.quit()

        return response_text

    def get_meta(self) -> ModelMeta:
        return ModelMeta(id="alice-web", access_type="web")
