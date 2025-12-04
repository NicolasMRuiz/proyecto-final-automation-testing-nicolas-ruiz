from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout(driver, base_url, logger):
    login=LoginPage(driver)
    inv=InventoryPage(driver)
    cart=CartPage(driver)
    chk=CheckoutPage(driver)
    login.open_login(base_url)
    login.login("standard_user","secret_sauce")
    WebDriverWait(driver,10).until(EC.url_contains("/inventory.html"))
    inv.add_first_item_to_cart()
    inv.go_to_cart()
    cart.go_to_checkout()
    chk.fill_info("Nicolas","Ruiz","1878")
    chk.finish_order()
    assert "THANK YOU" in chk.get_complete_text().upper()
