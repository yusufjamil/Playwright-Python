import time

from playwright.sync_api import expect


def test_UIChecks(page) :
    #Hide/Display and Placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/", wait_until = "domcontentloaded")
    #time.sleep(5)
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name = "Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #Alerts
    page.on("dialog", lambda dialog:dialog.accept())
    page.get_by_role("button", name = "Confirm").click()
    #time.sleep(5)

    #Mouse Hover
    page.locator("#mousehover").hover()
    top_link=page.get_by_role("link",name = "Top").click()
    expect(top_link).to_be_visible()
    top_link.click()

    #Frame handling
    pageFrame = page.frame_locator("#courses-iframe")
    all_access_link=pageFrame.get_by_role("link", name = "All Access plan").click()
    expect(all_access_link).to_be_visible()
    all_access_link.click()
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers!")

    # check the rice of the price equal to 37
    # Identify price column
    # Identify rice row
    # Extract the price of the rice
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()) :
        if page.locator("th").nth(index).filter(has_text = "Price").count() > 0 :
            priceColValue = index
            print(f"Price column value is {priceColValue} ")
            break

    riceRow = page.locator("tr").filter(has_text = "Rice")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")

#Record and playback
#playwright codegen https://rahulshettyacademy.com/client





