import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


def pytest_addoption(parser):
    parser.addoption(
        "--hold-browser",
        action="store_true",
        default=False,
        help="Do not close browser after tests"
    )


@pytest.fixture(scope="session")
def driver(request):
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--start-maximized")
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    yield driver

    # Закрываем браузер только если не передан --hold-browser
    print("Is browser holding?", request.config.getoption("--hold-browser"))
    if not request.config.getoption("--hold-browser"):
        driver.quit()
