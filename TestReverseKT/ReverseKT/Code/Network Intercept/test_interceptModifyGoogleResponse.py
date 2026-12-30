
from playwright.sync_api import expect
import re


def modify_response(route):

    response = route.fetch()

    original_body = response.text()

    # Extract original title
    original_title = re.search(
        r"<title>(.*?)</title>",
        original_body,
        re.IGNORECASE
    )

    # Modify response
    modified_body = original_body.replace(
        "Google",
        "Playwright"
    )

    # Extract modified title
    modified_title = re.search(
        r"<title>(.*?)</title>",
        modified_body,
        re.IGNORECASE
    )

    print("\n========== RESPONSE INTERCEPTION ==========")

    print("Original URL:", response.url)
    print("HTTP Status Code:", response.status)

    if original_title:
        print("Original Page Title:", original_title.group(1))

    if modified_title:
        print("Modified Page Title:", modified_title.group(1))

    print("Response Modification: Successful")

    print("===========================================\n")

    route.fulfill(
        response=response,
        body=modified_body
    )


def test_modify_google_response(page):

    page.route(
        "https://www.google.com/",
        modify_response
    )

    page.goto("https://www.google.com")

    print("Browser Page Title:", page.title())

    page.screenshot(path="google_modified_response.png")

    page.wait_for_timeout(5000)
