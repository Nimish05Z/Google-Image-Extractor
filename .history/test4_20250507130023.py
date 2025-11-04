import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os
import time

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
url = "https://www.google.com/search?tbm=isch&q=jal+mahal"  # Replace with the actual URL
driver.get(url)

# Wait for the page to load
time.sleep(5)

try:
	# Locate and click on the 8th image with class 'mNsIhb'
	image_elements = driver.find_elements(By.CLASS_NAME, 'mNsIhb')
	image_elements[7].click()  # Click the 8th image to open the modal

	# Wait for the modal to open and the high-quality image to load
	high_quality_image = WebDriverWait(driver, 10).until(
		EC.presence_of_element_located((By.CSS_SELECTOR, '.sFlh5c.FyHeAf.iPVvYb')))

	# Extract the high-quality image 'src' attribute
	high_quality_src = high_quality_image.get_attribute('src')

	# Save the image data into a JSON file
	image_data = {
		'high_quality_src': high_quality_src,
	}

	with open('high_quality_image.json', 'w') as f:
		json.dump(image_data, f, indent=4)

	print("High-quality image src saved successfully:", high_quality_src)

	# Wait for 10 seconds to observe the action
	time.sleep(10)

except Exception as e:
	print(f"An error occurred: {e}")

# Close the browser
driver.quit()
