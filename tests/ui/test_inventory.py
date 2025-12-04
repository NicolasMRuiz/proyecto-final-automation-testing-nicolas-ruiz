from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_inventory(driver, base_url, logger):
    login=LoginPage(driver)
    inv=InventoryPage(driver)
    login.open_login(base_url)
    login.login("standard_user","secret_sauce")
    WebDriverWait(driver,10).until(EC.url_contains("/inventory.html"))
    name,price,_=inv.get_first_item()
    assert name and price.startswith("$")
