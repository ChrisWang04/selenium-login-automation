from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import pytest

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_name_input(driver):

    file_path = "file://" + os.path.abspath("page.html")

    driver.get(file_path)

    name_input = driver.find_element(By.ID, "name")
    submit_button = driver.find_element(By.ID, "submit")
    message = driver.find_element(By.ID, "message")

    name_input.send_keys("Chris Wang")
    submit_button.click()

    assert message.text == "Hello, Chris Wang"

def test_empty_name(driver):
    file_path = "file://" + os.path.abspath("page.html")
    driver.get(file_path)
    submit_button = driver.find_element(By.ID, "submit")
    message = driver.find_element(By.ID, "message")
    submit_button.click()

    assert message.text == "please enter your name"
