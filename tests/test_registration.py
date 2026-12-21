import random
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestRegistration:
    def test_registration_success(self, driver):
        email = f"test_{random.randint(100000, 999999)}@example.com"
        password = "password123"

        driver.find_element(*Locators.LOGIN_REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MODAL))
        driver.find_element(*Locators.NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.SUBMIT_PASSWORD_INPUT))

        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.SUBMIT_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        assert driver.find_element(*Locators.USER_NAME).text == "User."
        assert driver.find_element(*Locators.AVATAR).is_displayed()

        driver.quit()
