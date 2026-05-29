from appium.webdriver.common.appiumby import AppiumBy

class CalculatorLocators:

    DIGIT_2 = (AppiumBy.ID, "com.google.android.calculator:id/digit_2")
    DIGIT_3 = (AppiumBy.ID, "com.google.android.calculator:id/digit_3")
    PLUS = (AppiumBy.ID, "com.google.android.calculator:id/op_add")
    EQUALS = (AppiumBy.ID, "com.google.android.calculator:id/eq")
    RESULT = (AppiumBy.ID, "com.google.android.calculator:id/result_final")