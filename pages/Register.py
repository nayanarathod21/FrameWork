'''from selenium import webdriver
import time

from selenium.webdriver.common.by import By

opt=webdriver.ChromeOptions()
opt.add_experimental_option("detach", True)
driver=webdriver.Chrome(options=opt)
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
time.sleep(2)
#driver.find_element(By.XPATH,"//a[.='Register']").click()
class RegisterPage:
    def register_link(self):
        register=driver.find_element('xpath','//a[text()="Register"]')
        register.click()
    def gender_icon(self):
        gender=driver.find_element('id','gender-female')
        gender.click()
    def FirstName_textfield(self):
        FirstName=driver.find_element('id','FirstName')
        FirstName.send_keys("python")
    def LastName_textfield(self):
        LastName=driver.find_element('id','LastName')
        LastName.send_keys("selenium")
    def Email_textfield(self):
        pass_Email=driver.find_element('id','Email')
        pass_Email.send_keys("nayanarthd@gmail.com")
    def Password_textfield(self):
        pass_Password=driver.find_element('id','Password')
        pass_Password.send_keys("nayanarthd")
    def comfirm_pass(self):
        pass_confirm =driver.find_element('id','ConfirmPassword')
        pass_confirm .send_keys("nayanarthd")
    def register_btn(self):
        click_register =driver.find_element('id','register-button')
        click_register.click()

register_page=RegisterPage()
register_page.register_link()
register_page.FirstName_textfield()
register_page.LastName_textfield()
register_page.Email_textfield()
register_page.Password_textfield()
register_page.comfirm_pass()
register_page.register_btn()'''
#=====================================
#create base page
class BasePage:
    def __init__(self,driver):
        self.driver = driver
    def send_keys(self,locator,text):
        ele3 = self.driver.find_element(*locator)
        ele3.clear()
        ele3.send_keys(text)
    def click(self,locator):
        ele4 = self.driver.find_element(*locator)
        ele4.click()

class RegisterPage(BasePage):
    register_lnk=('xpath','//a[text()="Register"]')#nate single cot works here
    gender=('id','gender-female')
    FirstName=('id','FirstName')
    LastName=('id','LastName')
    email_cred=('id','Email')
    Password_cred=('id','Password')
    comfirm_pass=('id','ConfirmPassword')
    Register_btn=('id','register-button')

    def __init__ (self,driver):
        super().__init__(driver)

    def register(self):
       self.click(self.register_lnk)
       self.click(self.gender)
       self.send_keys(self.FirstName,"nayana")
       self.send_keys(self.LastName,"rthd")
       self.send_keys(self.email_cred,"nayanarthd@gmail.com")
       self.send_keys(self. Password_cred,"nayanarthd")
       self.send_keys(self.comfirm_pass,"nayanarthd")
       self.click(self.Register_btn)
