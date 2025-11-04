import datetime
import json
import os
import random
import time

import pyautogui
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

# --- List and Select Profile ---
profiles_dir = os.path.abspath("./Chrome Profiles")
available_profiles = [name for name in os.listdir(profiles_dir) if os.path.isdir(os.path.join(profiles_dir, name))]

if not available_profiles:
    print("❌ No Chrome profiles found.")
    exit()

print("Available Chrome profiles:")
for i, name in enumerate(available_profiles):
    print(f"{i+1}. {name}")

choice = input("Enter profile number to use (default 1): ").strip()
selected_profile = available_profiles[int(choice) - 1] if choice.isdigit() and 0 < int(choice) <= len(available_profiles) else available_profiles[0]

print(f"✅ Using Chrome profile: {selected_profile}")

# --- Launch with Selected Profile ---
user_data_dir = os.path.join(profiles_dir, selected_profile)

# Chrome options
options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={user_data_dir}")
# options.add_argument(f"--profile-directory={profile_directory}")

# Create driver
driver_path = ChromeDriverManager().install()
if driver_path:
    driver_name = driver_path.split("/")[-1]
    if driver_name != "chromedriver":
        driver_path = "/".join(driver_path.split("/")[:-1] + ["chromedriver.exe"])
        os.chmod(driver_path, 0o755)
driver = webdriver.Chrome(service=Service(driver_path), options=options)

# //////////////////////////////////////////////////////////////////////////////////////////


# URL of the webpage to scrape
url = "https://www.google.com/search?tbm=isch&q=Sunset+over+mountains"  # Replace with your target URL
driver.get(url)

# Wait for the page to load completely
WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "mNsIhb")))

# Refetch all elements with the class 'mNsIhb'
image_elements = driver.find_elements(By.CLASS_NAME, "mNsIhb")

# Click on the 8th image (index 7)
try:
    image_element = image_elements[0]  # 8th image
    image_element.click()

    # Wait for the modal to open and full-size image to be present
    full_size_img = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "sFlh5c")))  # Adjust class name if necessary

    # Get the src of the full-size image
    full_size_src = full_size_img.get_attribute("src")
    print(f"Full-size image URL: {full_size_src}")

    # Store the full-size image URL in a dictionary (thumbnail URL could be included if needed)
    images = {"thumbnail": image_element.find_element(By.TAG_NAME, "img").get_attribute("src"), "full_size": full_size_src}

    # Save the image URLs to a JSON file
    output_file = "high_quality_image.json"
    with open(output_file, "w") as file:
        json.dump(images, file, indent=4)

    print(f"High-quality image sources have been saved to {output_file}")

    # Close the modal by clicking outside it or pressing the ESC key (implement as needed)
    driver.find_element(By.XPATH, "//body").click()  # Adjust the selector as necessary
    time.sleep(1)  # Wait for the modal to close

except Exception as e:
    print(f"An error occurred: {e}")

# Close the WebDriver
driver.quit()
