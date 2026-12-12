import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

options = Options()
options.page_load_strategy = 'eager'

# Path to where you extracted geckodriver.exe
service = Service(executable_path=r"C:\Users\ooh7a\Desktop\PythonProjects\Python_pkgs\geckodriver.exe")

# Pass the service into the Firefox webdriver
driver = webdriver.Firefox(service=service, options = options)

driver.get("http://nostarch.com/")

try:

    html_elem = driver.find_element(By.TAG_NAME, 'html')
    html_elem.send_keys(Keys.END)
    html_elem.send_keys(Keys.HOME)
    print('Success.')
except Exception as e:
    print(f"Was not able to complete the order. Error: {e}")