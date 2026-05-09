#importing required functions or methods from selenium webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#Creating class LoginPage and initializing driver and timeout
class LoginPage():
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        #creating xpath for all required fields and buttons
        self.username = (By.NAME,"username")
        self.password = (By.NAME, "password")
        self.submit = (By.XPATH,"//button[@type='submit']")
        dashboard = (By.XPATH, "//h6[text()='Dashboard']")
        self.logout=(By.CLASS_NAME,"oxd-userdropdown-name")
        error_msg = (By.XPATH,"//p[contains(@class, 'oxd-alert-content-text')]")

    #loading the url
    def load(self,url):
        self.driver.get(url)

    #passing username and password to respective fields to log in to the webpage
    def login(self,uname,pwd):
        self.wait.until(EC.visibility_of_element_located(self.username)).send_keys(uname)
        self.wait.until(EC.visibility_of_element_located(self.password)).send_keys(pwd)
        self.wait.until(EC.element_to_be_clickable(self.submit)).click()

    #explicit wait until the page loads and moves to next page and if dashboard is visible then login successful
    def is_login_successful(self):
        try:
            self.wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
            return True
        except:
            return False

    #Waits till 30 seconds (default) for element's presence if exceeds the error message is thrown and it extract's the error
    def get_error_message(self):
        try:
            return self.wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]"))).text
        except:
            return None