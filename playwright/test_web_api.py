from playwright.sync_api import expect

from utils.apiBase import APIUtils


def test_e2e_web_api(playwright, user_credentials) :
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()

    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill(user_credentials["userEmail"])
    page.get_by_placeholder("enter your passsword").fill(user_credentials["userPassword"])
    page.get_by_role("button", name = "Login").click()
    page.get_by_role("button", name = "ORDERS").click()

    row = page.locator("tr").filter(has_text = orderId)
    expect(row).to_be_visible()
    row.get_by_role("button", name = "View").click()
    expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    browser.close()

