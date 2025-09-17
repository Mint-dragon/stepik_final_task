from pages.base_page import BasePage
from pages.locators import HeaderLocators

class Header(BasePage):
    def go_to_login_page(self):
        login_link = self.browser.find_element(*HeaderLocators.LOGIN_LINK)
        login_link.click()
        alert = self.browser.switch_to.alert
        alert.accept()
    
    def should_be_login_link(self):
        assert self.is_element_present(*HeaderLocators.LOGIN_LINK), "Login link is not presented"