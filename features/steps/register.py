import time
from behave import *
from features.pages.Accountpage import Account_page
from features.pages.homepage import Homepage
from features.pages.registerpage import RegisterPage


def generate_email():
    email="arts" + time.strftime("%H%M%S") + "@gmail.com"
    return email

@given ('I was navigated to register page')
def register_page(context):
#    time.sleep(3)
    context.home_page=Homepage(context.driver)
    context.home_page.click_on_register_button()
    context.register_page=context.home_page.select_register_option()

@when ('I enter all details')
def enter_details(context):
    for row in context.table:
        context.register_page.enter_first_name(row["first_name"])
        context.register_page.enter_last_name(row["last_name"])
        context.register_page.enter_email(generate_email())
        context.register_page.Enter_phone_number(row["phone_number"])
        context.register_page.enter_password(row["password"])
        context.register_page.enter_confirm_password("12345")
        context.register_page.click_on_privacy_policy()
        context.register_page.click_on_select_newsletter()

@when ('I enter necessary details')
def enter_necessary_details(context):
    context.register_page.enter_first_name("Gopi")
    context.register_page.enter_last_name("Tolusuri")
    context.register_page.enter_email(generate_email())
    context.register_page.Enter_phone_number("9948398045")
    context.register_page.enter_password("12345")
    context.register_page.enter_confirm_password("12345")
    context.register_page.click_on_privacy_policy()

@when ('I do not enter details')
def enter_some_necessary_details(context):
    context.register_page.enter_first_name("")
    context.register_page.enter_last_name("")
    context.register_page.enter_email("")
    context.register_page.Enter_phone_number("")
    context.register_page.enter_password("")
    context.register_page.enter_confirm_password("")
    context.register_page.click_on_privacy_policy()

@when ('I enter duplicate details')
def enter_duplicate_details(context):
    context.register_page.enter_first_name("Gopi")
    context.register_page.enter_last_name("Tolusuri")
    context.register_page.enter_email("artsgopi298@gmail.com")
    context.register_page.Enter_phone_number("9948398045")
    context.register_page.enter_password("12345")
    context.register_page.enter_confirm_password("12345")
    context.register_page.click_on_privacy_policy()

@when ('I click on create account')
def create_button(context):
    context.register_page.click_on_create_account()

@then ('The account should be created')
def create_account(context):
    account_page = Account_page(context.driver)
#    time.sleep(5)
    excepted_message="Hi Your Account Has Been Created!"
    assert excepted_message in account_page.successful_account_creation_message()

@then ('proper warning message should be displayed as enter the details')
def warning_message(context):
    assert context.register_page.first_name_warning_message("First Name must be between 1 and 32 characters!")
    assert context.register_page.last_name_warning_message("Last Name must be between 1 and 32 characters!")
    assert context.register_page.email_warning_message('E-Mail Address does not appear to be valid!')
    assert context.register_page.telephone_warning_message('Telephone must be between 3 and 32 characters!')
    assert context.register_page.password_warning_message("Password must be between 4 and 20 characters!")

@then('proper warning message should be displayed as already existed')
def warning_message(context):
    context.register_page.Top_warning_message()