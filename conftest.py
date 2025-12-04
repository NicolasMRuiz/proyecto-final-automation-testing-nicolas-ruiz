import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.config import BASE_URL, SCREENSHOTS_DIR
from utils.logger import get_logger

@pytest.fixture(scope="session")
def logger():
    return get_logger("proyecto_final")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture
def driver(logger):
    opt=Options()
    opt.add_argument("--window-size=1366,768")
    driver=webdriver.Chrome(options=opt)
    logger.info("Browser start")
    yield driver
    logger.info("Browser quit")
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome=yield
    rep=outcome.get_result()
    if rep.when=="call" and rep.failed:
        driver=item.funcargs.get("driver")
        if driver:
            fname=f"{item.name}_{int(time.time()*1000)}.png"
            path=SCREENSHOTS_DIR/fname
            driver.save_screenshot(str(path))
            if hasattr(rep,"extra"):
                from pytest_html import extras
                rep.extra.append(extras.image(str(path)))
