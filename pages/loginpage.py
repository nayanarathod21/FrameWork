'''from selenium import webdriver
opt=webdriver.ChromeOptions()
opt.add_experimental_option("detach", True)
driver=webdriver.Chrome(options=opt)

driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
#create construcure
class LoginPage:
    def click_login(self):
      login=driver.find_element('xpath',"//a[text()='Log in']")
      login.click()
    def enter_email(self):
        email_btn = driver.find_element('id',"Email")
        email_btn.clear()
        email_btn.send_keys("nayanarthd@gmail.com")
    def enter_password(self):
        password_btn =driver.find_element('id',"Password")
        password_btn.clear()
        password_btn.send_keys("nayanarthd")
    def click_login_btn(self):
        login_btn = driver.find_element('xpath','//input[@value="Log in"]')
        login_btn.click()

login_page = LoginPage()
login_page.click_login()
login_page.enter_email()
login_page.enter_password()
login_page.click_login_btn()

'''
#============================================================================
#after base_page created (inheritance) follow this below stepd then move--->goto test_login
#from pages.base_page import BasePage
class BasePage:#copied from base_page
    def __init__(self,driver):
        self.driver = driver
    def send_keys(self,locator,text): #used tupple
        ele1 = self.driver.find_element(*locator)#unpacking
        ele1.clear()
        ele1.send_keys(text)
    def click(self,locator):
        ele2 = self.driver.find_element(*locator)#unpacking
        ele2.click()
class LoginPage(BasePage):
    log_in=('xpath',"//a[text()='Log in']")
    email_cred=('id','Email')
    password_cred=('id','Password')
    log_in_btn=(('xpath','//input[@value="Log in"]'))

    def __init__(self,driver):
       super().__init__(driver)

    def login(self):
        self.click(self.log_in)
        self.send_keys(self.email_cred,"python123@gmail.com")
        self.send_keys(self.password_cred,"python@123")
        self.click(self.log_in_btn)
#============================================================
