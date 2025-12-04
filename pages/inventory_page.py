from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE=(By.CLASSNAME,"title")
    ITEMS=(By.CLASSNAME,"inventory_item")
    CART_BADGE=(By.CLASSNAME,"shopping_cart_badge")
    CART_LINK=(By.CLASSNAME,"shopping_cart_link")

    def get_title(self):
        return self.find(self.TITLE).text

    def get_first_item(self):
        item=self.find(self.ITEMS)
        name=item.find_element(By.CLASS_NAME,"inventory_item_name").text
        price=item.find_element(By.CLASS_NAME,"inventory_item_price").text
        btn=item.find_element(By.CLASS_NAME,"btn_inventory")
        return name,price,btn

    def add_first_item_to_cart(self):
        _,_,btn=self.get_first_item()
        btn.click()

    def get_cart_count(self):
        try: return int(self.find(self.CART_BADGE).text)
        except: return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
