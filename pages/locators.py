from selenium.webdriver.common.by import By

class HeaderLocators():

    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")

class LoginPageLocators():
    LOGIN_FORM = (By.CLASS_NAME, "login_form")
    REGISTER_FORM = (By.CLASS_NAME, "register_form")

class ProductPageLocators():
    ADD_TO_BASKET_BUTTON = (By.CLASS_NAME, "btn-add-to-basket")
    PRODUCT_NAME = (By.CSS_SELECTOR, "div.product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "div.product_main p.price_color")

    #добавлены нейронкой - проверить (вроде работают)
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.alert-success")
    BASKET_PRODUCT_NAME = (By.CSS_SELECTOR, "div.alert-success strong")
    BASKET_PRODUCT_PRICE = (By.CSS_SELECTOR, "div.alert-info strong")
