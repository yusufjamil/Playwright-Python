Feature: Order Transaction
    Tests related to Order Transactions

  Scenario: Verify Order Details message shown in details page
    Given place the item order with <username> and <password>
    And the user is on the landing page
    When I login to portal with <username> and <password>
    And I navigate to orders page
    And select the orderId
    Then order message is successfully displayed
    Examples:
    | username              |     | password    |
    | rahulshetty@gmail.com |     | Iamking@000 |

