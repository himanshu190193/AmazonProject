from operator import truediv
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.support.expected_conditions import title_is
from selenium.webdriver.support.wait import WebDriverWait
from base_page.Login_Amazon_Page import Login_Amazon
from utilities import excel_utils
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker

class Test_01_AmazonLogin:
    url = Read_Config.get_url()
    logger = Log_Maker.log_gen()
    path = ".\\test_data\\amazon_login_data.xlsx"



    def test_title_verification(self,setup):
        self.logger.info("********logs-title-verification****")
        self.driver = setup
        self.driver.get(self.url)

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

    def test_valid_login(self, setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.url)

        self.lp = Login_Amazon(self.driver)
        self.lp.click_login()
        self.rows = excel_utils.get_row_count(self.path, "Sheet1")
        print(self.rows)

        for r in range(2, self.rows + 1):
            self.username = excel_utils.read_data(self.path, "Sheet1", r, 1)
            self.password = excel_utils.read_data(self.path, "Sheet1", r, 2)

        self.lp.enter_username(self.username)
        self.lp.click_continue()

        self.lp.enter_password(self.password)
        self.lp.click_signIn()
        self.driver.close()






