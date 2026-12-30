from playwright.sync_api import expect

def modify_request(route):

    print("Original URL:", route.request.url)

    modified_url = route.request.url.replace(
        "Python",
        "Playwright"
    )

    route.continue_(url=modified_url)


def test_modify_google_request(page):

    page.route("**/search?*", modify_request)

    page.goto("https://www.google.com")

    search_box = page.locator("textarea[name='q']")
    search_box.fill("Python")
    search_box.press("Enter")

    expect(page.locator("body")).to_contain_text("Playwright")