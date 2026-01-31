import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utilities import configReader


def before_scenario(context,scenario):
    browser_name=configReader.read_configuration("basic info","browser")
    if browser_name=="Chrome":
        chrome_options=Options()
        chrome_options.add_argument("--headless")
        context.driver=webdriver.Chrome(options=chrome_options)
    elif browser_name=="Firefox":
        context.driver=webdriver.Firefox()
    elif browser_name=='Edge':
        context.driver=webdriver.Edge()
    else:
        print("Browser not supported")

#    chrome_options=Options()
#    chrome_options.add_argument("--headless")
#    context.driver=webdriver.Chrome(options=chrome_options)

    context.driver.maximize_window()
    context.driver.implicitly_wait(10)
    context.driver.get(configReader.read_configuration("basic info","url"))

def after_scenario(context,scenario):
    context.driver.quit()

def after_step(context,step):
    if step.status=="failed":
        allure.attach(context.driver.get_screenshot_as_png(),name="screenshot",attachment_type=AttachmentType.PNG)