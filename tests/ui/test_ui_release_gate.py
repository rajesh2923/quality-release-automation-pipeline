import pytest

from pages.login_page import LoginPage
from utils.config_reader import ConfigReader


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.release
def test_user_can_login_successfully_for_release_gate(driver):
    config = ConfigReader.get_config()
    ui_config = config["ui"]

    login_page = LoginPage(driver)
    login_page.open_url(ui_config["base_url"])
    login_page.login(ui_config["username"], ui_config["password"])

    assert login_page.is_products_page_visible(), "Products page is not visible after login"
    assert login_page.is_cart_icon_visible(), "Cart icon is not visible after login"
