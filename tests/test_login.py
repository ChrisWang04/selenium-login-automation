from pages.login_page import LoginPage


def test_login_sucess(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("Chris")
    page.enter_password("Chris0429*")
    page.click_login()

    assert page.get_message() == "Login successful"


def test_login_empty(driver):
    page = LoginPage(driver)
    page.open()
    page.click_login()

    assert page.get_message() == "Please enter username and password"


def test_invalid_username(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_password("wrongpass")
    page.enter_username("Bob")
    page.click_login()

    assert page.get_message() == "Invalid username"


def test_invalid_password(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("Chris")
    page.enter_password("password")
    page.click_login()
    assert page.get_message() == "Password must be 8 characters with numbers and symbol"


def test_wrong_password(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("Chris")
    page.enter_password("Chris0429&")
    page.click_login()
    assert page.get_message() == "Incorrect password"


def test_toggle_password(driver):
    page = LoginPage(driver)
    page.open()
    assert page.get_password_type() == "password"
    page.click_toggle_password()
    assert page.get_password_type() == "text"
    page.click_toggle_password()
    assert page.get_password_type() == "password"
