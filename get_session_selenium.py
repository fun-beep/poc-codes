from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

options = Options()
# options.add_argument("--headless")  # Run in headless mode
options.add_argument("--disable-gpu")  # Disable GPU rendering (for stability)
options.add_argument("--no-sandbox")

# ⬇ key lines to bypass SSL warnings
options.add_argument("--ignore-certificate-errors")
options.add_argument("--ignore-ssl-errors")
options.add_argument("--allow-insecure-localhost")

service = Service("E:\\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

for i in range(100):
	# Step 1: Open the login page
	time.sleep(0.5)
	driver.get("https://172.22.184.100/Didgah/UserLogin/Login")
	time.sleep(1)

	# Step 2: Find input fields
	username_input = driver.find_element(By.ID, 'txtClientUsername')  # or By.ID, etc.
	password_input = driver.find_element(By.ID, 'txtClientPassword')

	# Step 3: Enter credentials
	username_input.send_keys('user03')
	password_input.send_keys('Uu123456')

	time.sleep(0.5)

	# Step 4: Find and click login button
	login_button = driver.find_element(By.XPATH, '//*[@id="cmdClientLogin"]')  # Adjust selector
	login_button.click()

	time.sleep(2)

	cookies = driver.get_cookies()
	one = cookies[0]["value"]
	two = cookies[1]["value"]
	print(one)
	print(two)
	time.sleep(0.5)

driver.quit()
