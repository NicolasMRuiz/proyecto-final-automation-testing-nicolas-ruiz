from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USER_INPUT=(By.ID,"user-name")
    PASS_INPUT=(By.ID,"password")
    LOGIN_BTN=(By.ID,"login-button")
    ERROR_MSG=(By.CSS_SELECTOR,"h3[data-test='error']")

    def open_login(self, base_url):
        self.open(base_url)

    def login(self, user, pwd):
        self.type(self.USER_INPUT,user)
        self.type(self.PASS_INPUT,pwd)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        try: return self.find(self.ERROR_MSG).text
        except: return ""
