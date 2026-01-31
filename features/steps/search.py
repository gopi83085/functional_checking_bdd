from behave import *

from features.pages import search_result
from features.pages.homepage import Homepage
from features.pages.search_result import SearchResult

@given ('I got navigated to homepage')
def navigated_homepage(context):
    context.homepage=Homepage(context.driver)
    context.homepage.homepage_title_displayed()

@when ('I search for a valid product in the search box')
def search_valid_product(context):
    context.homepage.enter_the_product_name("HP")

@when ('I search for a invalid product in the search box')
def search_invalid_product(context):
    context.homepage.enter_the_product_name("Honda")

@when ('Click on search button')
def click_search_button(context):
    context.search_result=context.homepage.click_on_search_button()

@when ("I enter without product in the search box")
def without_product(context):
    context.homepage.enter_the_product_name("")

@then ('Valid product should be displayed in search results')
def valid_product_displayed(context):
    context.search_result.search_result_displayed()

@then ('Proper message should be displayed in search results')
def proper_message_displayed(context):
    assert context.search_result.no_product_displayed("There is no product that matches the search criteria.")
