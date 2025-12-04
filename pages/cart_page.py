from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    ITEMS=(By.CLASS_NAME,"cart_item")
    CHECKOUT=(By.ID,"checkout")

    def get_items(self):
        return self.find_all(self.ITEMS)

    def get_first_item_name(self):
        items=self.get_items()
        if not items: return ""
        return items[0].find_element(By.CLASS_NAME,"inventory_item_name").text

    def go_to_checkout(self):
        self.click(self.CHECKOUT)
