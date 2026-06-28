from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AccountRegistration:
    #Locators
    register_click = "//*[@id='navbar-collapse-header']/div/a[2]"
    username_enter = "//*[@id='input-username']"
    firstname_enter = "//*[@id='input-firstname']"
    lastname_enter = "//*[@id='input-lastname']"
    email_enter = "//*[@id='input-email']"
    dropdown_select = "//*[@id='input-country']"
    password_enter = "//*[@id='input-password']"
    confirm_click = "//div[@id='button-register']//button[contains(@class, 'hidden-xs')]"
    text_check = "//*[@id='register']/div/div[1]/h3"

    #Constructor
    def __init__(self, driver):
        self.driver = driver

    #Actions
    def clickRegister(self):
        register_cl = self.driver.find_element(By.XPATH, self.register_click)
        register_cl.click()

    def setUsername(self, username):
        username_e = self.driver.find_element(By.XPATH, self.username_enter)
        username_e.send_keys(username)

    def setFirstname(self, firstname):
        firstname_e = self.driver.find_element(By.XPATH, self.firstname_enter)
        firstname_e.send_keys(firstname)

    def setLastname(self, lastname):
        lastname_e = self.driver.find_element(By.XPATH, self.lastname_enter)
        lastname_e.send_keys(lastname)

    def setEmail(self, email):
        email_e = self.driver.find_element(By.XPATH, self.email_enter)
        email_e.send_keys(email)

    def selectCountry(self, country):
        country_e = self.driver.find_element(By.XPATH, self.dropdown_select)
        country_drop = Select(country_e)
        country_drop.select_by_visible_text(country)

    def setPassword(self, password):
        password_e = self.driver.find_element(By.XPATH, self.password_enter)
        password_e.send_keys(password)

    def setConfirmBtn(self):
        wait = WebDriverWait(self.driver, 15)
        confirm_e = wait.until(EC.element_to_be_clickable((By.XPATH, self.confirm_click)))
        confirm_e.click()

    def checkTextCheck(self):
        try:
            return self.driver.find_element(By.XPATH, self.text_check).text
        except:
            None





