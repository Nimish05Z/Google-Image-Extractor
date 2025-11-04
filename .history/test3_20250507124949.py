import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Chrome options with user profile
user_data_dir = "C:/Users/user/AppData/Local/Google/Chrome/User Data"
profile_directory = "Profile 21"
options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={user_data_dir}")
options.add_argument(f"--profile-directory={profile_directory}")

# Create driver with adjusted ChromeDriver path
driver_path = ChromeDriverManager().install()
if driver_path:
	driver_name = driver_path.split("/")[-1]
	if driver_name != "chromedriver":
		driver_path = "/".join(driver_path.split("/")[:-1] + ["chromedriver.exe"])
		os.chmod(driver_path, 0o755)

# Create the WebDriver instance
driver = webdriver.Chrome(service=Service(driver_path), options=options)

# URL of the webpage to scrape
url = "https://www.google.com/search?tbm=isch&q=Sunset+over+mountains"  # Replace with the actual URL
driver.get(url)

# Wait for 5 seconds to ensure the page has loaded
time.sleep(5)

# Locate and click on the 8th image with class 'mNsIhb'
try:
	image_elements = driver.find_elements(By.CLASS_NAME, 'mNsIhb')
	image_elements[0].click()  # Click the 8th image

	# Wait for 10 seconds after clicking to observe the modal
	time.sleep(10)

except Exception as e:
	print(f"An error occurred: {e}")

# Close the browser
driver.quit()
