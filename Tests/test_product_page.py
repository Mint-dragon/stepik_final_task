from pages.product_page import ProductPage
import pytest
from pages.locators import ProductPageLocators

class TestProductPage:
    
    @pytest.mark.parametrize('promo_offer', ["offer0", "offer1", "offer2", "offer3", "offer4", 
                                            "offer5", "offer6", 
                                            pytest.param("offer7", marks=pytest.mark.xfail(reason="Bugged link offer7")),
                                            "offer8", "offer9"])
    def test_guest_can_add_product_to_basket_with_promo(self, browser, promo_offer):
        link = f"{ProductPage.product_page_url}?promo={promo_offer}"
        page = ProductPage(browser, link)
        page.open()
        page.add_to_basket()
        page.solve_quiz_and_get_code()
        page.should_be_correct_product_name()
        page.should_be_correct_product_price()


    def test_guest_cant_see_success_message_after_adding_product_to_basket(self, browser):
        page = ProductPage(browser, ProductPage.product_page_url)
        page.open()
        page.add_to_basket()
        page.should_not_be_success_message() #должен провалиться т к сообщения появляются!

    def test_guest_cant_see_success_message(self, browser): #должен быть успешным т е не дб никаких сообщений
        page = ProductPage(browser, ProductPage.product_page_url)
        page.open()
        page.should_not_be_success_message()
    
    def test_message_disappeared_after_adding_product_to_basket(self, browser):
        page = ProductPage(browser, ProductPage.product_page_url)
        page.open()
        page.add_to_basket()
        page.should_dissapear_of_success_message() #должен провалиться!

