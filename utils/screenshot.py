class ScreenshotUtils:

    @staticmethod
    def capture(driver, file_name):
        driver.save_screenshot(file_name)