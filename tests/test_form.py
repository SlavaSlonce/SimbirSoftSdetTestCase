import allure
from selenium.webdriver.common.alert import Alert

from pages.form_page import FormPage


@allure.feature("Form Automation")
@allure.story("Fill and submit form")
def test_fill_and_submit_form(driver):
    driver.get("https://practice-automation.com/form-fields/")
    page = FormPage(driver)

    name = "TestUser"
    password = "securePass123"
    drinks = ["Milk", "Coffee"]
    color = "Yellow"
    email = "testuser@example.com"
    waited_alert_message = "Message received!"

    tools_count = page.count_tools()
    longest_tool = page.longest_tool()
    message = f"Инструментов в пункте \"Automation tools\": {tools_count},\nДлиннейшее название: \"{longest_tool}\" - {len(longest_tool)} символов"

    (
        page.enter_name(name)
         .enter_password(password)
         .select_drinks(drinks)
         .select_color(color)
         .select_automation_option("yes")
         .enter_email(email)
         .enter_message(message)
         .submit_form()
     )

    alert = Alert(driver)
    assert alert.text == waited_alert_message
    alert.accept()
