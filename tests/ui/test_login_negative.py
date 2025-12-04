import pytest
from pages.login_page import LoginPage
from utils.data_loader import load_users_csv

invalid=[(r["username"],r["password"]) for r in load_users_csv() if r["valid"].lower()=="false"]

@pytest.mark.parametrize("user,pwd", invalid)
def test_login_invalid(driver, base_url, logger, user, pwd):
    login=LoginPage(driver)
    login.open_login(base_url)
    login.login(user,pwd)
    assert login.get_error_message()!=""
