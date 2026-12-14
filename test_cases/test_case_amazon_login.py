from operator import truediv

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.support.expected_conditions import title_is
from selenium.webdriver.support.wait import WebDriverWait
from base_page.Login_Amazon_Page import Login_Amazon
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker

class Test_01_AmazonLogin:
    url = Read_Config.get_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    logger = Log_Maker.log_gen()

    @pytest.mark.sanity
    def test_title_verification(self,setup):
        self.logger.info("********logs-title-verification****")
        self.driver = setup
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver, 20)

        continue_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Continue shopping'] | //input[@value='Continue shopping']")
            )
        )
        continue_button.click()

        wait = WebDriverWait(self.driver, 10)
        exp_title = "Online Shopping site in India: Shop Online for Mobiles, Books, Watches, Shoes and More - Amazon.in"
        wait.until(EC.title_is(exp_title))
        act_title = self.driver.title
        if act_title == exp_title:
            print(act_title)
            assert True
        else:
            self.driver.save_screenshot(".\\base_page\\screenshots\\fail.png")
            assert False

    @pytest.mark.regression
    def test_valid_login(self, setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver, 20)
        continue_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Continue shopping'] | //input[@value='Continue shopping']")
            )
        )
        continue_button.click()

        self.lp = Login_Amazon(self.driver)
        self.lp.click_login()
        self.lp.enter_username(self.username)
        self.lp.click_continue()

        self.lp.enter_password(self.password)
        self.lp.click_signIn()
        self.driver.close()






