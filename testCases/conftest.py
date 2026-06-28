import pytest
import os
import undetected_chromedriver as uc
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium import webdriver
from datetime import datetime
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys


@pytest.fixture()
def setup(browser):
    if browser == 'chrome':
        print("Launching Chrome browser.........")
        options = uc.ChromeOptions()
        driver = uc.Chrome(options=options, version_main=149)
    elif browser == 'edge':
        print("Launching standard Edge browser.........")
        # Standard Selenium for Edge
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service)
    else:
        print("Launching Chrome browser.........")
        options = uc.ChromeOptions()
        driver = uc.Chrome(options=options, version_main=149)

    yield driver
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    report_dir = os.path.join(os.path.abspath(os.curdir), "reports")
    report_name = datetime.now().strftime("%d-%m-%Y %H-%M-%S") + ".html"

    config.option.htmlpath = os.path.join(report_dir, report_name)

def pytest_metadata(metadata):
    # Add your custom info
    metadata['Project Name'] = 'Opencart'
    metadata['Module Name'] = 'CustRegistration'
    metadata['Engineer'] = 'K Rakesh'

    # Remove default info you don't want to see
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)


