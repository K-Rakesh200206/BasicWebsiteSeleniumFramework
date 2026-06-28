import pytest

from pageObjects import *
from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistration
import time
import os
from utilities import randomeString
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen


class Test_001_AccountReg:
    base_url = ReadConfig.getApplicationUrl()
    logger = LogGen.loggen()

    @pytest.mark.sanity
    def test_account_reg(self,setup):
        self.__class__.logger.info("****** Test_001_AccountRegistration execution started ******")
        self.driver = setup
        self.__class__.logger.info("****** Launching the browser ******")
        self.driver.get(self.base_url)
        self.__class__.logger.info("****** Website loading ******")
        self.driver.maximize_window()
        self.__class__.logger.info("****** Browser window maximized ******")

        self.hp = HomePage(self.driver)
        self.__class__.logger.info("****** Click the Register Option ******")
        self.hp.clickRegister()
        self.__class__.logger.info("****** Wait for sometime till browser verifies the bot captcha ******")
        self.reg = AccountRegistration(self.driver)
        self.driver.implicitly_wait(20)
        self.__class__.logger.info("****** Enter the username ******")
        self.usn = randomeString.random_username_generator()
        self.reg.setUsername(self.usn)
        self.__class__.logger.info("****** Enter the firstname ******")
        self.firstn = ReadConfig.getFirstName()
        self.reg.setFirstname(self.firstn)
        self.__class__.logger.info("****** Enter the lastname ******")
        self.lastn = ReadConfig.getLastName()
        self.reg.setLastname(self.lastn)
        self.__class__.logger.info("****** Enter the email ******")
        self.email = randomeString.random_email_generator()+'@gmail.com'
        self.reg.setEmail(self.email)
        self.__class__.logger.info("****** Select the country ******")
        self.cnt = ReadConfig.getCountry()
        self.reg.selectCountry(self.cnt)
        self.__class__.logger.info("****** Enter the password ******")
        self.passwrd = randomeString.random_password_generator()
        self.reg.setPassword(self.passwrd)
        self.__class__.logger.info("****** Wait for 15 seconds till the captcha is verified... ******")
        print("Wait for 15 seconds till the captcha is verified....")
        time.sleep(15)

        self.reg.setConfirmBtn()
        self.driver.implicitly_wait(20)
        self.__class__.logger.info("****** Verify the text displayed after registration ******")
        self.confirmtext=self.reg.checkTextCheck()
        if self.confirmtext == "Welcome to OpenCart, your account has been created":
            self.__class__.logger.info("****** Account registration successful ******")
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath("./screenshots/test_001_AccountReg.png"))
            self.__class__.logger.info("****** Account registration failed ******")
            assert False
        self.__class__.logger.info("****** Test_001_AccountRegistration execution ended ******")