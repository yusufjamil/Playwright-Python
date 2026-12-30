import time

from playwright.sync_api import expect


def test_UIValidationDynamicScript(page) :
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    # Value = "Sign In" should be taken as name="signin"
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text = "iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct = page.locator("app-card").filter(has_text = "Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    time.sleep(5)

def test_childWindowHandle(page) :
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newPage_info :
        page.get_by_text("Free Access to InterviewQues/ResumeAssistance/Material").click()
        childPage = newPage_info.value
        text = childPage.locator(".red").text_content()
        print(text)
    time.sleep(5)
    #Please email us at mentor@rahulshettyacademy.com with below template to receive response
    words = text.split("at")
    #words[0]="Please email us"
    #words[1]="mentor@rahulshettyacademy.com with below template to receive response"
    email = words[1].strip().split(" ")[0]
    assert email == "mentor@rahulshettyacademy.com"

