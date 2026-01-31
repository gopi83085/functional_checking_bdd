Feature: Search functionality
  
  Scenario: Search for a valid product
    Given I got navigated to homepage
    When I search for a valid product in the search box
    When Click on search button
    Then Valid product should be displayed in search results

  Scenario: Search for a invalid product
    Given I got navigated to homepage
    When I search for a invalid product in the search box
    When Click on search button
    Then Proper message should be displayed in search results

  Scenario: Search without a product
    Given I got navigated to homepage
    When I enter without product in the search box
    When Click on search button
    Then Proper message should be displayed in search results