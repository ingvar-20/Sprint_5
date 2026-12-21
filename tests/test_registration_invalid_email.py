from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestRegistrationInvalidEmail:
    def test_registration_invalid_email(self, driver):
        driver.find_element(*Locators.LOGIN_REGISTRATION_BUTTON).click()
        
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MODAL))
        driver.find_element(*Locators.NO_ACCOUNT_BUTTON).click()
        
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.SUBMIT_PASSWORD_INPUT))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys("invalid_email")
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys("password123")
        driver.find_element(*Locators.SUBMIT_PASSWORD_INPUT).send_keys("password123")
        driver.find_element(*Locators.CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(Locators.ERROR_MESSAGE))
        assert driver.find_element(*Locators.ERROR_MESSAGE).text == "Ошибка"
        assert len(driver.find_elements(*Locators.FIELD_ERROR)) == 3

        driver.quit()
 