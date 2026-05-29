from appium import webdriver
from configparser import ConfigParser

class DriverManager:

    @staticmethod
    def get_driver():
        config = ConfigParser()
        config.read("config/config.ini")

        desired_caps = {
            "platformName": config.get("mobile", "platformName"),
            "deviceName": config.get("mobile", "deviceName"),
            "automationName": config.get("mobile", "automationName"),
            "appPackage": config.get("mobile", "appPackage"),
            "appActivity": config.get("mobile", "appActivity")
        }

        driver = webdriver.Remote(
            "http://localhost:4723/wd/hub",
            desired_caps
        )

        driver.implicitly_wait(10)
        return driver