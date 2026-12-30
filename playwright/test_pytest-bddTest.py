import pytest
from pytest_bdd import given, when, then, parsers, scenario
from pathlib import Path

from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils

# Resolve feature file relative to this Python file
FEATURE_FILE = (
    Path(__file__).resolve().parent
    / "features"
    / "orderTransaction.feature"
)

# Connect feature file with pytest
@scenario(
    str(FEATURE_FILE),
    "Verify Order Details message shown in details page"
)
def test_order_transaction():
    pass

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright, username, password, shared_data):
    user_credentials = {}
    user_credentials["userEmail"] = username
    user_credentials["userPassword"] = password

    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data['orderId'] = orderId

@given('the user is on the landing page')
def user_is_on_landing_page(playwright, browserInstance, shared_data):
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    shared_data['login_page'] = loginPage

@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, shared_data):
    loginPage = shared_data['login_page']
    dashboardPage = loginPage.login(username, password)
    shared_data['dashboardPage'] = dashboardPage

@when('I navigate to orders page')
def navigate_to_orders_page(playwright, shared_data):
    dashboardPage = shared_data['dashboardPage']
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    shared_data['orderHistoryPage'] = orderHistoryPage

@when('select the orderId')
def select_orderId(playwright, shared_data):
    orderHistoryPage = shared_data['orderHistoryPage']
    orderId = shared_data['orderId']
    ordersDetailsPage = orderHistoryPage.selectOrder(orderId)
    shared_data['ordersDetailsPage'] = ordersDetailsPage

@then('order message is successfully displayed')
def order_message_successfully_displayed(playwright, shared_data):
    ordersDetailsPage = shared_data['ordersDetailsPage']
    ordersDetailsPage.verifyOrderMessage()




