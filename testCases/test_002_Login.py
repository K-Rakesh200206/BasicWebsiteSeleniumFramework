from pageObjects import *
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from pageObjects.AccountRegistrationPage import AccountRegistration
import time
import os
import pytest
from utilities import randomeString
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

class Test_002_Login:
    base_url = ReadConfig.getApplicationUrl()
    logger = LogGen.loggen()

    @pytest.mark.sanity
    def test_account_reg(self,setup):
        self.__class__.logger.info("****** Test_002_LoginPage execution started ******")
        self.driver = setup
        self.__class__.logger.info("****** Launching the browser ******")
        self.driver.get(self.base_url)
        self.__class__.logger.info("****** Website loading ******")
        self.driver.maximize_window()
        self.__class__.logger.info("****** Browser window maximized ******")

        self.hp = HomePage(self.driver)
        self.__class__.logger.info("****** Click the Login Option ******")
        self.hp.clickLogin()
        self.__class__.logger.info("****** Wait for sometime till browser verifies the bot captcha ******")
        self.reg = LoginPage(self.driver)
        self.driver.implicitly_wait(20)
        self.__class__.logger.info("****** Enter the email ******")
        self.emailid = ReadConfig.getEmail()
        self.reg.clickEmail(self.emailid)
        self.__class__.logger.info("****** Enter the password ******")
        self.passWord = ReadConfig.getPassword()
        self.reg.clickPassword(self.passWord)
        self.__class__.logger.info("****** Click the Login Option ******")
        self.reg.clickLogin()
        self.__class__.logger.info("****** Enter the security pin ******")
        self.PIN = ReadConfig.getPin()
        self.reg.enterPin(self.PIN)
        self.__class__.logger.info("****** Click the Continue button ******")
        self.reg.clickContinue()
        self.targetpage = self.reg.isLoggedIn()
        if self.targetpage==True:
            self.__class__.logger.info("****** Account Login successful ******")
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath("./screenshots/test_002_Login.png"))
            self.__class__.logger.info("****** Account Login failed ******")
            assert False
