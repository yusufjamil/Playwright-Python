import json

import pytest
from playwright.sync_api import expect

from pageObjects.login import LoginPage
from pageObjects.dashboard import DashboardPage
from pageObjects.orderDetails import OrderDetailsPage
#from utils.apiBase import APIUtils
from utils.apiBaseFramework import APIUtils
with open('data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright,browserInstance, user_credentials):
    userName =user_credentials['userEmail']
    password = user_credentials['userPassword']

    # create order orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage =loginPage.login(userName, password)
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    ordersDetailsPage =orderHistoryPage.selectOrder(orderId)
    ordersDetailsPage.verifyOrderMessage()


