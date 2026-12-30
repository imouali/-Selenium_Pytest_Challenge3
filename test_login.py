import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_URL = "https://the-internet.herokuapp.com/login"
SECURE_URL = "https://the-internet.herokuapp.com/secure"


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()


def login(driver, username, password):
    driver.get(LOGIN_URL)

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


# TEST 1: Login page opens successfully
def test_access_granted(driver):
    driver.get(LOGIN_URL)

    assert driver.current_url == LOGIN_URL
    assert driver.find_element(By.ID, "username").is_displayed()
    assert driver.find_element(By.ID, "password").is_displayed()


# TEST 2: Wrong username
def test_wrong_username(driver):
    login(driver, "wronguser", "SuperSecretPassword!")

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert "Your username is invalid!" in message.text
    assert driver.current_url != SECURE_URL


# TEST 3: Wrong password
def test_wrong_password(driver):
    login(driver, "tomsmith", "wrongpassword")

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert "Your password is invalid!" in message.text
    assert driver.current_url != SECURE_URL

# Test Jenkins automatic build
# TEST 4: Correct credentials
def test_correct_credentials(driver):
    login(driver, "tomsmith", "SuperSecretPassword!")

    WebDriverWait(driver, 10).until(
        EC.url_to_be(SECURE_URL)
    )

    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert driver.current_url == SECURE_URL
    assert "You logged into a secure area!" in message.text
# Test Jenkins automatic build