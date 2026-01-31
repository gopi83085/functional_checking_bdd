Feature: Login functionality

  @login_first @only
  Scenario: login with valid email and valid password
    Given I was on loginpage
    When I enter the valid email and valid password
       |email                 |password     |
       |artsgopi298@gmail.com | 12345       |
    When click on login button
    Then I was logged into account

  Scenario: login with valid email and invalid password
    Given I was on loginpage
    When I enter the valid email and invalid password
    When click on login button
    Then proper warning message should be displayed

  Scenario: login with invalid email and invalid password
    Given I was on loginpage
    When I enter the invalid email and invalid password
    When click on login button
    Then proper warning message should be displayed

  Scenario: login with invalid email and valid password
    Given I was on loginpage
    When I enter the invalid email and valid password
    When click on login button
    Then proper warning message should be displayed

  Scenario: login with without email and without password
    Given I was on loginpage
    When I do not enter the values
    When click on login button
    Then proper warning message should be displayed