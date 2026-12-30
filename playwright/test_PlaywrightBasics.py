import time

from playwright.sync_api import Page, expect


def test_playwrightBasics(playwright) :
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com")

def test_playwrightShortcut(page:Page) :
    page.goto("https://rahulshettyacademy.com")

def test_coreLocators(page:Page) :
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    #page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_label("Password:").fill("Learning@830$3mK")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    # Value = "Sign In" should be taken as name="signin"
    page.get_by_role("button", name = "Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)


def test_firefoxBrowser(playwright) :
        firefoxBrowser = playwright.firefox.launch(headless = False)
        page = firefoxBrowser.new_page()
        page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
        page.get_by_label("Username:").fill("rahulshettyacademy")
        #page.get_by_label("Password:").fill("Learning@830$3mK2")
        page.get_by_label("Password:").fill("Learning@830$3mK")
        page.get_by_role("combobox").select_option("teach")
        page.locator("#terms").check()
        page.get_by_role("link", name="terms and conditions").click()
        # Value = "Sign In" should be taken as name="signin"
        page.get_by_role("button", name="Sign In").click()
        expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
        #time.sleep(5)
        firefoxBrowser.close()



