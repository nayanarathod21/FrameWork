


class BasePage:
    def __init__(self,driver):
        self.driver = driver
    def send_keys(self,locator,text): #used tupple
        ele1 = self.driver.find_element(*locator)#unpacking
        ele1.clear()
        ele1.send_keys(text)
    def click(self,locator):
        ele2 = self.driver.find_element(*locator)#unpacking
        ele2.click()