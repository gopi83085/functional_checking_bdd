from selenium.webdriver.common.by import By

from features.pages.Accountpage import Account_page
from features.pages.basepage import BasePage


class Loginpage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    email_box_XPATH="//input[@id='input-email']"
    password_box_XPATH="//input[@id='input-password']"
    login_button_XPATH="//input[@type='submit']"
    proper_warning_message_XPATH="//div[@class ='alert alert-danger alert-dismissible']"

    def enter_email(self,email):
        self.driver.find_element(By.XPATH,self.email_box_XPATH).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH,self.password_box_XPATH).send_keys(password)

    def click_on_login_button(self):
        self.driver.find_element(By.XPATH,self.login_button_XPATH).click()

    def warning_message_displayed(self):
        return self.driver.find_element(By.XPATH,self.proper_warning_message_XPATH).is_displayed()