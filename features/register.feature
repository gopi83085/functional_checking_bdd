Feature: Create a account

  @create @two
  Scenario: Enter all the details
    Given I was navigated to register page
    When I enter all details
      |first_name|last_name|phone_number|password|
      |Gopi      |Tolusuri |9948398045  |12345   |
    When I click on create account
    Then The account should be created

  @create
  Scenario: Enter the necessary details
    Given I was navigated to register page
    When I enter necessary details
    When I click on create account
    Then The account should be created

  @test_now
  Scenario: without enter the details
    Given I was navigated to register page
    When I do not enter details
    When I click on create account
    Then proper warning message should be displayed as enter the details

  @create
  Scenario: register with duplicate details
    Given I was navigated to register page
    When I enter duplicate details
    When I click on create account
    Then proper warning message should be displayed as already existed