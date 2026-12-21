from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestAdvertisementUnauthorized:
    def test_advertisement_unauthorized(self, driver):
        driver.find_element(*Locators.PLACE_AD_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MODAL_TITLE))
        assert driver.find_element(*Locators.MODAL_TITLE).text == "Чтобы разместить объявление, авторизуйтесь"

        driver.quit()
