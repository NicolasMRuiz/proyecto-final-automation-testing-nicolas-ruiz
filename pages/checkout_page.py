from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST=(By.ID,"first-name")
    LAST=(By.ID,"last-name")
    ZIP=(By.ID,"postal-code")
    CONTINUE=(By.ID,"continue")
    FINISH=(By.ID,"finish")
    DONE=(By.CLASS_NAME,"complete-header")

    def fill_info(self,f,l,z):
        self.type(self.FIRST,f)
        self.type(self.LAST,l)
        self.type(self.ZIP,z)
        self.click(self.CONTINUE)

    def finish_order(self):
        self.click(self.FINISH)

    def get_complete_text(self):
        return self.find(self.DONE).text
