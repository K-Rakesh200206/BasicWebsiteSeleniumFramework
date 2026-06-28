import time
import pytest
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from utilities import XLUtils
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login_DDT:
    baseURL = ReadConfig.getApplicationUrl()
    logger = LogGen.loggen()  # Logger

    path = os.path.abspath(os.curdir)+"\\testdata\\Opencart_LoginData.xlsx"

    @pytest.mark.regression
    def test_login_ddt(self,setup):
        self.logger.info("**** Starting test_003_login_Datadriven *******")
        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        lst_status=[]

        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = HomePage(self.driver)  # HomePage Page Object Class
        self.lp = LoginPage(self.driver)  # LoginPage Page Object Class

        for r in range(2,self.rows+1):
            self.__class__.logger.info("****** Click on login ******")
            self.hp.clickLogin()
            self.__class__.logger.info("****** Wait for sometime till browser verifies the bot captcha ******")
            self.reg = LoginPage(self.driver)
            self.driver.implicitly_wait(20)
            self.__class__.logger.info("****** Entering the data ******")
            self.email=XLUtils.readData(self.path,"Sheet1",r,1)
            self.password = XLUtils.readData(self.path, "Sheet1", r, 2)
            self.exp = XLUtils.readData(self.path, "Sheet1", r, 3)
            self.lp.clickEmail(self.email)
            self.lp.clickPassword(self.password)
            self.lp.clickLogin()
            time.sleep(3)
            self.alertmsg=self.lp.isAlert()
            if self.alertmsg==False:
                self.__class__.logger.info("****** Enter the PIN ******")
                self.PIN = ReadConfig.getPin()
                self.reg.enterPin(self.PIN)
                self.lp.clickContinue()
            else:
                pass
            self.targetpage=self.lp.isLoggedIn()

            if self.exp=='Valid':
                if self.targetpage==True:
                    lst_status.append('Pass')
                    self.lp.clickLogout()
                else:
                    lst_status.append('Fail')
            elif self.exp=='Invalid':
                if self.targetpage == True:
                    lst_status.append('Fail')
                    self.lp.clickLogout()
                else:
                    lst_status.append('Pass')
        self.driver.close()
        #final validation
        if "Fail" not in lst_status:
            assert True
        else:
            assert False
        self.logger.info("******* End of test_003_login_Datadriven **********")
