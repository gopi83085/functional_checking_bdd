import time

from selenium.webdriver.common.by import By

from features.pages.basepage import BasePage
from features.pages.loginpage import Loginpage
from features.pages.registerpage import RegisterPage
from features.pages.search_result import SearchResult


class Homepage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    register_button_XPATH="//a[@title='My Account']"
    login_button_XPATH="//li//a[normalize-space()='Login']"
    excepted_title = "Your Store"
    search_box_NAME="search"
    search_button_click_XPATH="//button[@class='btn btn-default btn-lg']"
    register_button_click_XPATH="//li//a[normalize-space()='Register']"


    def click_on_register_button(self):
        self.click_on_element("register_button_XPATH",self.register_button_XPATH)
        time.sleep(3)

    def select_login_button(self):
        self.click_on_element("login_button_XPATH",self.login_button_XPATH)
        time.sleep(3)
        return Loginpage(driver=self.driver)

    def homepage_title_displayed(self):
        assert "Your Store" in self.driver.title

    def enter_the_product_name(self,product_name):
        self.enter_text("search_box_NAME",self.search_box_NAME,product_name)

    def click_on_search_button(self):
        self.click_on_element("search_button_click_XPATH",self.search_button_click_XPATH)
        return SearchResult(self.driver)

    def select_register_option(self):
        self.click_on_element("register_button_click_XPATH",self.register_button_click_XPATH)
        return RegisterPage(driver=self.driver)