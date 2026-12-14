Feature: Portfolio metadata API
  Scenario: Create a GBP portfolio
    Given the API is available
    When I create portfolio "BDD-100" with currency "GBP"
    Then the API returns status 201

  Scenario: Reject unsupported currency
    Given the API is available
    When I create portfolio "BDD-101" with currency "XXX"
    Then the API returns status 422
