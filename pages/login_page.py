from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # Locators for the Guru99 login page
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)

    def open(self, url):
        self.driver.get(url)

    def user_id_field(self):
        return self.wait.until(EC.visibility_of_element_located(self.USER_ID))

    def password_field(self):
        return self.wait.until(EC.visibility_of_element_located(self.PASSWORD))

    def login_button(self):
        return self.wait.until(EC.visibility_of_element_located(self.LOGIN_BUTTON))

    def reset_button(self):
        return self.wait.until(EC.visibility_of_element_located(self.RESET_BUTTON))

    def login(self, user_id, password):
        self.user_id_field().clear()
        self.user_id_field().send_keys(user_id)
        self.password_field().clear()
        self.password_field().send_keys(password)
        self.login_button().click()
