from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestLogout:
    def test_logout_success(self, driver):
        driver.find_element(*Locators.LOGIN_REGISTRATION_BUTTON).click()
        
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MODAL))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys("l34139262@gmail.com")
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys("fgh564yhfghe")
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.LOGOUT_BUTTON))
        driver.find_element(*Locators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(Locators.AVATAR))
        assert not driver.find_elements(*Locators.AVATAR)
        assert not driver.find_elements(*Locators.USER_NAME)
        assert driver.find_element(*Locators.LOGIN_REGISTRATION_BUTTON).is_displayed()

        driver.quit()
