from playwright.sync_api import expect
from utils.apiBase import APIUtils

#Tweaking url before request
def intercept_request(route) :
    route.continue_(url = "https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711d918ae2afd4c0b9f67e2")



def test_Network_1(page) :
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)
    page.get_by_placeholder("email@example.com").fill("yusufjamil75@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Yousuf1@")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    message = page.locator(".blink_me").text_content()
    print(message)

def test_sessionStorage(playwright) :
    api_utils = APIUtils()
    getToken = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    #Script to inject token in session local storage
    page.add_init_script(f""" localStorage.setItem('token', '{getToken}') """)
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text('Your Orders')).to_be_visible()


