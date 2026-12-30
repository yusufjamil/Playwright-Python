from playwright.sync_api import sync_playwright


def test_cookies(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    # Add Cookies
    context.add_cookies([
        {
            "name": "test_cookie",
            "value": "12345",
            "domain": "www.google.com",
            "path": "/"
        }
    ])

    page = context.new_page()
    page.goto("https://www.google.com")

# Get and Print Cookies
    print(context.cookies())

# Delete Cookies
    print(context.clear_cookies())

    browser.close()