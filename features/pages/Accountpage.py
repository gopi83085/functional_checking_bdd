from selenium.webdriver.common.by import By

from features.pages.basepage import BasePage


class Account_page(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    logged_into_account_page_XPATH="//h2[normalize-space()='My Account']"
    successful_message_XPATH="//h1[normalize-space()='Your Account Has Been Created!']"

    def logged_into_account(self):
        return self.driver.find_element(By.XPATH,self.logged_into_account_page_XPATH).is_displayed()

    def successful_account_creation_message(self):
        return self.driver.find_element(By.XPATH,self.successful_message_XPATH).text