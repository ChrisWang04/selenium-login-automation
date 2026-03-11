import os
from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.file_path = "file://" + os.path.join(project_root, "login.html")

    def open(self):
        self.driver.get(self.file_path)

    def enter_username(self, username):
        self.driver.find_element(By.ID, "username").clear()
        self.driver.find_element(By.ID, "username").send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_login(self):
        self.driver.find_element(By.ID, "login").click()

    def get_message(self):
        return self.driver.find_element(By.ID, "message").text

    def click_toggle_password(self):
        self.driver.find_element(By.ID, "toggle-password").click()

    def get_password_type(self):
        return self.driver.find_element(By.ID, "password").get_attribute("type")
