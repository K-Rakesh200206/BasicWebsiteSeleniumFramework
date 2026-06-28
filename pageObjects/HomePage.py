from selenium.webdriver.common.by import By

class HomePage:
    #Locators
    login_btn = "//*[@id='navbar-collapse-header']/div/a[1]"
    register_btn = "//*[@id='navbar-collapse-header']/div/a[2]"

    #Constructor
    def __init__(self, driver):
        self.driver = driver

    #Actions

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.login_btn).click()

    def clickRegister(self):
        self.driver.find_element(By.XPATH, self.register_btn).click()