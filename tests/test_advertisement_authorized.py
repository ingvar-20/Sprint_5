from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestAdvertisementAuthorized:
    def test_advertisement_authorized(self, driver):
        driver.find_element(*Locators.LOGIN_REGISTRATION_BUTTON).click()
        
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MODAL))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys("l34139262@gmail.com")
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys("fgh564yhfghe")
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        driver.find_element(*Locators.PLACE_AD_BUTTON).click()

        ad_title = "Тестовое название"

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.NAME_INPUT))
        driver.find_element(*Locators.NAME_INPUT).send_keys(ad_title)

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.DESCRIPTION_INPUT))
        driver.find_element(*Locators.DESCRIPTION_INPUT).send_keys("Описание тестового объявления")

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.PRICE_INPUT))
        driver.find_element(*Locators.PRICE_INPUT).send_keys("1000")

        driver.find_element(*Locators.CATEGORY_ARROW).click()
        driver.find_element(*Locators.CATEGORY_OPTION).click()

        driver.find_element(*Locators.CITY_ARROW).click()
        driver.find_element(*Locators.CITY_OPTION).click()

        driver.find_element(*Locators.CONDITION_NEW).click()
        driver.find_element(*Locators.PUBLISH_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://qa-desk.education-services.ru/"))
        driver.find_element(*Locators.AVATAR).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.MY_ADS_TITLE))
        assert driver.find_element(*Locators.MY_ADS_TITLE).text == "Мои объявления"
       
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.CARD_TITLE))
        assert driver.find_element(*Locators.CARD_TITLE).text == ad_title

        driver.quit()
