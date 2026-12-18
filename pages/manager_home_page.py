from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ManagerHomePage:
    MANAGER_LINK = (By.XPATH, "//a[normalize-space()='Manager']")
    NEW_CUSTOMER_LINK = (By.XPATH, "//a[normalize-space()='New Customer']")

    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)

    def manager_link(self):
        return self.wait.until(EC.visibility_of_element_located(self.MANAGER_LINK))

    def new_customer_link(self):
        return self.wait.until(EC.visibility_of_element_located(self.NEW_CUSTOMER_LINK))
