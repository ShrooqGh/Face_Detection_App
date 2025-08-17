# -*- coding: utf-8 -*-


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

class   GetLocation:
    def getLocation():
        options = Options()
        options.add_argument("--use-fake-ui-for-media-stream")
        timeout = 20
        driver = webdriver.Chrome(executable_path = 'chromedriver.exe', chrome_options=options)
        driver.get("https://mycurrentlocation.net/")
        wait = WebDriverWait(driver, timeout)
        location = driver.find_elements_by_xpath('//*[@id="locationname"]')
        location = [x.text for x in location]
        location = str(location[0])
        location ='This is location of unauthorized user is : '+ (location)
        driver.quit()
        return (location)