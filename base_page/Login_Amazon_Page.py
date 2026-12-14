import driver
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By


class Login_Amazon:
    btn_login = '//span[@id = "nav-link-accountList-nav-line-1"]'
    textbox_username = "//input[@id = 'ap_email_login']"
    btn_continue = "//input[@class= 'a-button-input']"
    textbox_password = "//input[@id = 'ap_password']"
    btn_signIn = "//input[@id= 'signInSubmit']"

    def __init__(self,driver):
        self.driver = driver

    def click_login(self):
        self.driver.find_element(By.XPATH, self.btn_login).click()

    def enter_username(self, username):
        self.driver.find_element(By.XPATH, self.textbox_username).send_keys(username)

    def click_continue(self):
        self.driver.find_element(By.XPATH, self.btn_continue).click()

    def enter_password(self, password):
        self.driver.find_element(By.XPATH, self.textbox_password).send_keys(password)

    def click_signIn(self):
        self.driver.find_element(By.XPATH, self.btn_signIn).click()











