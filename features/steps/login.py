import time

from behave import *
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from features.pages.homepage import Homepage
from features.pages.loginpage import Loginpage
from features.pages.Accountpage import Account_page


def generate_invalid_email():
    email="arts" + time.strftime("%H%M%S") + "@gmail.com"
    return email

@given('I was on loginpage')
def loginpage(context):
    home_page=Homepage(context.driver)
    context.login_page=home_page.click_on_register_button()
    context.login_page=home_page.select_login_button()

@when('I enter the valid email and valid password')
def enter_valid_email_password(context):
    time.sleep(3)
    for row in context.table:
        context.login_page.enter_email(row["email"])
        context.login_page.enter_password(row["password"])

@when ('I enter the valid email and invalid password')
def enter_valid_email_invalid_password(context):
    context.login_page.enter_email("artsgopi298@gmail.com")
    context.login_page.enter_password("123456")

@when ('I enter the invalid email and valid password')
def enter_invalid_email_password(context):
    context.login_page.enter_email(generate_invalid_email())
    context.login_page.enter_password("12345")

@when('I enter the invalid email and invalid password')
def step_impl(context):
    context.login_page.enter_email(generate_invalid_email())
    context.login_page.enter_password("123456")

@when ('I do not enter the values')
def no_values(context):
    context.login_page.enter_email("")
    context.login_page.enter_password("")

@when ('click on login button')
def click_login(context):
    context.login_page.click_on_login_button()
    time.sleep(3)

@then ('I was logged into account')
def enter_into_account(context):
    account_page=Account_page(context.driver)
    assert account_page.logged_into_account()

@then('proper warning message should be displayed')
def step_impl(context):
    assert context.login_page.warning_message_displayed()
