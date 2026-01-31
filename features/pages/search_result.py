from selenium.webdriver.common.by import By

from features.pages.basepage import BasePage


class SearchResult(BasePage):

    def __init__(self,driver):
        super().__init__(driver)


    product_showed_LINKTEXT="HP LP3065"
    warning_message_XPATH="//p[contains(text(),'There is no product that matches the search criter')]"

    def search_result_displayed(self):
        self.driver.find_element(By.LINK_TEXT,self.product_showed_LINKTEXT)

    def no_product_displayed(self,warning_message):
        return self.driver.find_element(By.XPATH,self.warning_message_XPATH).text.strip()==warning_message
