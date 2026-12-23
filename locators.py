from selenium.webdriver.common.by import By

BASE_URL = "https://qa-desk.education-services.ru/"


class Locators:
    LOGIN_REGISTRATION_BUTTON = (By.CSS_SELECTOR, "button.buttonSecondary.inButtonText")
    PLACE_AD_BUTTON = (By.CSS_SELECTOR, "button.buttonPrimary.inButtonText")
    AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "button.spanGlobal.btnSmall")

    MODAL = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")
    MODAL_TITLE = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR h1.h1")
    NO_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Нет аккаунта']")
    LOGIN_BUTTON = (By.XPATH, ".//form[@class='popUp_shell__LuyqR']//button[@type='submit']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Создать аккаунт']")
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, "button.popUp_XBtn__uEwoB")

    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_PASSWORD_INPUT = (By.NAME, "submitPassword")

    FIELD_ERROR = (By.CSS_SELECTOR, "div.input_inputError__fLUP9")
    ERROR_MESSAGE = (By.XPATH, ".//div[@class='popUp_inputColumn__RgD8n']//span[text()='Ошибка']")

    NAME_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "textarea[placeholder='Описание товара']")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_ARROW = (By.XPATH, ".//input[@name='category']/following-sibling::button")
    CATEGORY_OPTION = (By.XPATH, ".//button[.//span[text()='Книги']]")
    CITY_ARROW = (By.XPATH, ".//input[@name='city']/following-sibling::button")
    CITY_OPTION = (By.XPATH, ".//button[.//span[text()='Санкт-Петербург']]")
    CONDITION_NEW = (By.XPATH, ".//label[text()='Новый']")
    CONDITION_USED = (By.XPATH, ".//label[text()='Б/У']")
    PUBLISH_BUTTON = (By.XPATH, ".//button[text()='Опубликовать']")

    MY_ADS_TITLE = (By.XPATH, ".//h1[text()='Мои объявления']")
    CARD = (By.CSS_SELECTOR, "div.card")
    CARD_TITLE = (By.XPATH, "(.//div[@class='card']//h2[@class='h2' and text()='Тестовое название'])")
