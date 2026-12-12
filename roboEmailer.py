#! python 3
# roboEmailer - Takes a specified email and send a string of email to it.

import sys
import time
from selenium.webdriver.chrome.service import Service
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


if len(sys.argv) >= 3:
    receiver_email = str(sys.argv[1])
    email_subject = "Defaulting to this subject because I can't guess to length of the subject from the command line!"
    email_body = " ".join(sys.argv[2:])
else:
    receiver_email = input("Enter the receiver's email: ")
    email_subject = input("Enter the email's subject: ")
    email_body = input("Enter the email's body: ")

options = Options()

# Specify chrome's absolute path
options.add_argument(r"C:\Users\ooh7a\AppData\Local\Google\Chrome\User Data")

# Specify the user profile
options.add_argument("profile-directory=Profile 3")

# Block detection
options.add_argument("--disable-blink-features=AutomationControlled")

service = Service(executable_path=r"C:\Users\ooh7a\Desktop\PythonProjects\Python_pkgs\chromedriver.exe")

# Pass the service into the Firefox webdriver
driver = webdriver.Chrome(service=service, options=options)

# TODO: Get to a new email page
driver.get("https://mail.google.com/mail/u/0/#inbox?compose=new")

try:
    # Wait for the tab to load the login screen
    elem = WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.NAME, 'identifier')))
except Exception as e:
    print(f"An Error has occured: {str(e)}")

try:
    # Idenfity the email input box and type the email
    email_login = driver.find_element(By.NAME, 'identifier')
    email_login.send_keys('#####@gmail.com')

    # Identify the first next button and click it
    email_submit = driver.find_element(By.ID, 'identifierNext')
    email_submit.click()

    # Wait for the password tab to load

    WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.NAME, 'Passwd')))

    # Identify the password input feild and type the password
    pass_login = driver.find_element(By.NAME, 'Passwd')
    pass_login.send_keys('#######')

    # Identify the last next button and click it
    pass_submit = driver.find_element(By.ID, 'passwordNext')
    pass_submit.click()

    # Wait until we're fully logged in and the compose element is visible
    WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.XPATH, '//div[text()="Compose"]')))
    email_compose = driver.find_element(By.XPATH, '//div[text()="Compose"]')
    email_compose.click()
except Exception as e:
    print(f"An Error has occured: {str(e)}")

# TODO: Locate the elements
email_id = '//div[@aria-label="To recipients"]'
subject_id = 'subjectbox'
body_id = '//div[@aria-label="Message Body"]'
send_id = '//div[text()="Send"]'

try:
    email_elem = driver.find_element(By.XPATH, email_id)
    email_elem.send_keys(receiver_email)

    subject_elem = driver.find_element(By.ID, subject_id)
    subject_elem.send_keys(email_subject)

    body_elem = driver.find_element(By.XPATH, body_id)
    body_elem.send_keys(body_id)

    send_elem = driver.find_element(By.ID, send_id)
    send_elem.click()
except Exception as e:
    print(f"An Error has occured: {str(e)}")

time.sleep(15)

try:
    driver.quit()
except:
    pass