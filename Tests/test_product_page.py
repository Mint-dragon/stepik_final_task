from pages.product_page import ProductPage
import pytest

class TestProductPage:
    
    def test_guest_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, ProductPage.product_page_url)
        page.open()
        page.add_to_basket()
        page.should_be_correct_product_name()
        page.should_be_correct_product_price()
    
@pytest.mark.parametrize('promo_offer', ["offer0", "offer1", "offer2", "offer3", "offer4", 
                                         "offer5", "offer6", 
                                         pytest.param("offer7", marks=pytest.mark.xfail(reason="Bugged link offer7")),
                                         "offer8", "offer9"])
def test_guest_can_add_product_to_basket_with_promo(browser, promo_offer):
    link = f"{ProductPage.product_page_url}?promo={promo_offer}"
    page = ProductPage(browser, link)
    page.open()
    page.add_to_basket()
    page.should_be_correct_product_name()
    page.should_be_correct_product_price()

