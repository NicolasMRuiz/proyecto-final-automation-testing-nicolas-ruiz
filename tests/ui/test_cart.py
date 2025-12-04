from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_cart(driver, base_url, logger):
    login=LoginPage(driver)
    inv=InventoryPage(driver)
    cart=CartPage(driver)
    login.open_login(base_url)
    login.login("standard_user","secret_sauce")
    WebDriverWait(driver,10).until(EC.url_contains("/inventory.html"))
    name,_,_=inv.get_first_item()
    inv.add_first_item_to_cart()
    inv.go_to_cart()
    WebDriverWait(driver,10).until(EC.url_contains("/cart.html"))
    assert name in cart.get_first_item_name()
