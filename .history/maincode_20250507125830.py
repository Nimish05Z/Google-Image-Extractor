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
url = "https://www.google.com/search?tbm=isch&q=amer+fort"  # Replace with the actual URL
driver.get(url)

# Wait for the page to load
time.sleep(5)

# Initialize a list to store the high-quality image URLs
image_data_list = []

try:
    # Locate all the image elements with class 'mNsIhb'
    image_elements = driver.find_elements(By.CLASS_NAME, "mNsIhb")

    # Loop through the first 5 images (or fewer if less than 5 are found)
    for i in range(min(5, len(image_elements))):
        try:
            # Click on the ith image to open the modal
            image_elements[i].click()

            # Wait for the modal to open and the high-quality image to load
            high_quality_image = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sFlh5c.FyHeAf.iPVvYb")))

            # Extract the high-quality image 'src' attribute
            high_quality_src = high_quality_image.get_attribute("src")

            # Append the high-quality image src to the list
            image_data_list.append({"image_index": i, "high_quality_src": high_quality_src})

            print(f"Extracted high-quality image {i+1}: {high_quality_src}")

            # Wait for 2 seconds between each iteration
            time.sleep(2)

            # Close the modal by clicking outside of it or pressing escape
            driver.execute_script("document.body.click()")
            time.sleep(2)

        except Exception as e:
            print(f"An error occurred with image {i+1}: {e}")

    # Save the collected image data into a JSON file
    with open("high_quality_images.json", "w") as f:
        json.dump(image_data_list, f, indent=4)

    print("High-quality image sources saved successfully!")

except Exception as e:
    print(f"An error occurred: {e}")

# Close the browser
driver.quit()
