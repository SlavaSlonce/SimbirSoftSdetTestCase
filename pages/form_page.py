import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as ec


class FormPage:
    TIMEOUT = 0

    locators = {
        "name_input": (By.ID, "name-input"),
        "password_input": (By.CSS_SELECTOR, "input[type='password']"),
        "drink_checkboxes": (By.XPATH, "input[@name='fav_drink']"),
        "color_radios": (By.XPATH, "input[@name='fav_color']"),
        "automation_select": (By.ID, "automation"),
        "email_input": (By.ID, "email"),
        "message_textarea": (By.ID, "message"),
        "submit_button": (By.XPATH, "//button[@id='submit-btn']"),
        "tools_list": (By.CSS_SELECTOR, "form#feedbackForm ul li")
    }

    def __init__(self, driver):
        self.driver = driver

    def wait_for(self, locator, clickable=False):
        wait = WebDriverWait(self.driver, self.TIMEOUT)
        if clickable:
            return wait.until(ec.element_to_be_clickable(locator))
        return wait.until(ec.presence_of_element_located(locator))

    def _enter_text(self, locator_key: str, text: str):
        elem = self.wait_for(self.locators.get(locator_key))
        elem.clear()
        elem.send_keys(text)
        return self

    def enter_name(self, name: str):
        self._enter_text("name_input", name)
        return self

    def enter_password(self, password: str):
        self._enter_text("password_input", password)
        return self

    def select_drinks(self, drinks: list[str]):
        checkboxes = self.driver.find_elements(*self.locators["drink_checkboxes"])
        for cb in checkboxes:
            if cb.get_attribute("value") in drinks and not cb.is_selected():
                cb.click()
        return self

    def select_color(self, color: str):
        radios = self.driver.find_elements(*self.locators["color_radios"])
        for rb in radios:
            if rb.get_attribute("value") == color:
                rb.click()
                break
        return self

    def select_automation_option(self, option: str = "yes"):
        select_element = self.wait_for(self.locators["automation_select"])
        select = Select(select_element)
        select.select_by_value(option)
        return self

    def count_tools(self):
        items = self.driver.find_elements(*self.locators["tools_list"])
        return len(items)

    def longest_tool(self):
        items = self.driver.find_elements(*self.locators["tools_list"])
        return max((el.text for el in items), key=len)

    def enter_email(self, email: str):
        self._enter_text("email_input", email)
        return self

    def enter_message(self, message: str):
        self._enter_text("message_textarea", message)
        return self

    def submit_form(self):
        btn = self.wait_for(self.locators["submit_button"], clickable=True)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        # self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(2)
        btn.click() # Без принудительного скролла на кнопку клик не работает (возможно кнопка чем-то перекрыта)
        return self
