from urllib import request

import pytest

def pytest_addoption(parser):
    parser.addoption("--browser-name", action="store", default="chrome", help="browser selection")
    parser.addoption("--url-name", action="store", default="https://rahulshettyacademy.com/client", help="browser selection")

@pytest.fixture
def user_credentials(request):
    return request.param

@pytest.fixture
def browserInstance(playwright, request):
    browser_name = request.config.getoption("--browser-name")
    url_name = request.config.getoption("--url-name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(url_name)
    yield page
    context.close()
    browser.close()