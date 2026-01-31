import time

from selenium.webdriver.common.by import By

from features.pages.basepage import BasePage


class RegisterPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)

    first_name_XPATH="//input[@name='firstname']"
    last_name_XPATH="//input[@name='lastname']"
    enter_email_XPATH="//input[@name='email']"
    phone_number_XPATH="//input[@name='telephone']"
    password_XPATH="//input[@name='password']"
    confirm_password_XPATH="//input[@name='confirm']"
    Privacy_checkbox_XPATH="//input[@name='agree']"
    select_newsletter_CSS_Selector="input[value='1'][name='newsletter']"
    create_account_XPATH="//input[@type='submit']"

    first_name_warning_XPATH="//div[contains(text(),'First Name must be between 1 and 32 characters!')]"
    last_name_warning_XPATH="//div[contains(text(),'Last Name must be between 1 and 32 characters!')]"
    email_waning_XPATH="//div[contains(text(),'E-Mail Address does not appear to be valid!')]"
    Telephone_warning_XPATH="//div[contains(text(),'Telephone must be between 3 and 32 characters!')]"
    password_warning_XPATH="//div[contains(text(),'Password must be between 4 and 20 characters!')]"
    privacy_warning_message_XPATH="//div[@class='alert alert-danger alert-dismissible']"

    Top_warning_message_XPATH="//div[@class='alert alert-danger alert-dismissible']"

    def enter_first_name(self,first_name):
        self.driver.find_element(By.XPATH,self.first_name_XPATH).send_keys(first_name)

    def enter_last_name(self,last_name):
        self.driver.find_element(By.XPATH,self.last_name_XPATH).send_keys(last_name)

    def enter_email(self,email):
        self.driver.find_element(By.XPATH,self.enter_email_XPATH).send_keys(email)

    def Enter_phone_number(self,phone_number):
        self.driver.find_element(By.XPATH,self.phone_number_XPATH).send_keys(phone_number)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH,self.password_XPATH).send_keys(password)

    def enter_confirm_password(self,confirm_password):
        self.driver.find_element(By.XPATH,self.confirm_password_XPATH).send_keys(confirm_password)

    def click_on_privacy_policy(self):
        self.driver.find_element(By.XPATH,self.Privacy_checkbox_XPATH).click()

    def click_on_select_newsletter(self):
        self.driver.find_element(By.CSS_SELECTOR,self.select_newsletter_CSS_Selector).click()

    def click_on_create_account(self):
        self.driver.find_element(By.XPATH,self.create_account_XPATH).click()
        time.sleep(3)

    def first_name_warning_message(self,First_Name_excepted_message):
        return self.driver.find_element(By.XPATH,self.first_name_warning_XPATH).text==First_Name_excepted_message

    def last_name_warning_message(self,Last_Name_excepted_message):
        return self.driver.find_element(By.XPATH,self.last_name_warning_XPATH).text==Last_Name_excepted_message

    def email_warning_message(self,E_Mail_excepeted_message):
        return self.driver.find_element(By.XPATH,self.email_waning_XPATH).text==E_Mail_excepeted_message

    def telephone_warning_message(self,Telephone_excepted_message):
        return self.driver.find_element(By.XPATH,self.Telephone_warning_XPATH).text==Telephone_excepted_message

    def password_warning_message(self,Password_excepeted_message):
        return self.driver.find_element(By.XPATH,self.password_warning_XPATH).text==Password_excepeted_message

    def privacy_warning_message(self):
        return self.driver.find_element(By.XPATH,self.privacy_warning_message_XPATH).text

    def Top_warning_message(self):
        return self.driver.find_element(By.XPATH,self.Top_warning_message_XPATH).text