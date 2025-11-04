from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json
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

driver = webdriver.Chrome(service=Service(driver_path), options=options)

# URL of the webpage to scrape
url = "https://www.google.com/search?tbm=isch&q=Sunset+over+mountains"  # Replace with your target URL
driver.get(url)

# Wait for the page to load completely
WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'mNsIhb')))

# Refetch all elements with the class 'mNsIhb'
image_elements = driver.find_elements(By.CLASS_NAME, 'mNsIhb')

# Click on the 8th image (index 7)
try:
	image_element = image_elements[0]  # 8th image
	image_element.click()

	# Wait for the modal to open and full-size image to be present
	full_size_img = WebDriverWait(driver, 10).until(
		EC.presence_of_element_located((By.CLASS_NAME, 'sFlh5c'))  # Adjust class name if necessary
	)

	# Get the src of the full-size image
	full_size_src = full_size_img.get_attribute('src')
	print(f"Full-size image URL: {full_size_src}")

	# Store the full-size image URL in a dictionary (thumbnail URL could be included if needed)
	images = {
		"thumbnail": image_element.find_element(By.TAG_NAME, 'img').get_attribute('src'),
		"full_size": full_size_src
	}

	# Save the image URLs to a JSON file
	output_file = "high_quality_image.json"
	with open(output_file, 'w') as file:
		json.dump(images, file, indent=4)

	print(f"High-quality image sources have been saved to {output_file}")

	# Close the modal by clicking outside it or pressing the ESC key (implement as needed)
	driver.find_element(By.XPATH, "//body").click()  # Adjust the selector as necessary
	time.sleep(1)  # Wait for the modal to close

except Exception as e:
	print(f"An error occurred: {e}")

# Close the WebDriver
driver.quit()
