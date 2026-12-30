from playwright.sync_api import Playwright
from pytest_playwright.pytest_playwright import playwright

from conftest import user_credentials

loginPayload = {
    "userEmail": "yusufjamil75@gmail.com",
    "userPassword":"Yousuf1@"
}
ordersPayload = {
    "orders":[{"country":"India","productOrderedId":"6960eae1c941646b7a8b3ed3"},{"country":"India","productOrderedId":"6960eac0c941646b7a8b3e68"},{"country":"India","productOrderedId":"6960ea76c941646b7a8b3dd5"}]
}

class APIUtils :

    def getToken(self, playwright : Playwright) :
        user_email = user_credentials['userEmail']
        user_password = user_credentials['userPassword']
        api_request_context = playwright.request.new_context(base_url = "https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login", data = {"userEmail" :"rahulshetty@gmail.com", "userPassword" : "Iamking@000"})
        assert response.ok
        print(response.json())
        responseBody = response.json()
        return responseBody["token"]



    def createOrder(self, playwright : Playwright, user_credentials) :
      token =  self.getToken(playwright, user_credentials)
      api_request_context = playwright.request.new_context(base_url = "https://rahulshettyacademy."
                                                                        "com")
      response = api_request_context.post("/api/ecom/order/create-order",
                                            data = ordersPayload,
                                            headers ={"Authorization" : token,
                                            "Content-Type" : "application/json"})
      print(response.json())
      responseBody = response.json()
      orderId = responseBody["orders"][0]
      return orderId
