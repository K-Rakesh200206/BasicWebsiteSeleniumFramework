from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    login_btn = "//*[@id='account-login']/div[2]/div/div[1]/form/div[3]/div[1]/button[1]"
    email_field = "//*[@id='input-email']"
    password_field = "//*[@id='input-password']"
    logout_btn = "//*[@id='navbar-collapse-header']/div/a[2]"
    welcome_txt = "//*[@id='short-cut']/h2[1]"
    pin_entry = "//*[@id='input-pin']"
    continue_btn = "//*[@id='account-security']/div[2]/div/div[1]/form/div[2]/button"
    alert_txt = "//div[contains(@class, 'alert-danger')]"

    def __init__(self,driver):
        self.driver = driver

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.login_btn).click()

    def clickEmail(self,emailids):
        emailID = self.driver.find_element(By.XPATH, self.email_field)
        emailID.send_keys(emailids)

    def clickPassword(self,passwords):
        Password = self.driver.find_element(By.XPATH, self.password_field)
        Password.send_keys(passwords)

    def clickLogout(self):
        self.driver.find_element(By.XPATH, self.logout_btn).click()

    def enterPin(self,pin):
        PiN = self.driver.find_element(By.XPATH, self.pin_entry)
        PiN.send_keys(pin)

    def clickContinue(self):
        self.driver.find_element(By.XPATH, self.continue_btn).click()

    def isAlert(self):
        try:
            wait = WebDriverWait(self.driver, 10)
            target_element = wait.until(EC.presence_of_element_located((By.XPATH, self.alert_txt)))
            return target_element.is_displayed()
        except:
            return False

    def isLoggedIn(self):
        try:
            # Wait up to 10 seconds for the 'My Account' header to become visible
            wait = WebDriverWait(self.driver, 20)
            target_element = wait.until(EC.visibility_of_element_located((By.XPATH, self.welcome_txt)))
            return target_element.is_displayed()
        except:
            return False