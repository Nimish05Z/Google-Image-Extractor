import datetime
import json
import os
import random
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import pyautogui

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
selected_profile = available_profiles[int(choice)-1] if choice.isdigit() and 0 < int(choice) <= len(available_profiles) else available_profiles[0]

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

# Open Instagram Chat
TARGET_USERNAME = "17845947255288454"  # Replace with the actual target username
TYPING_PHRASE = "Hey, is this rashi_ka446 your id?"  # Replace with the actual typing phrase
time.sleep(1)  # Wait for the browser to open

try:
	link = f"https://www.instagram.com/direct/t/{TARGET_USERNAME}/"
	driver.get(link)
except Exception as e:
	print("Error opening target chat:", e)
	driver.quit()
	exit()

time.sleep(1200)  # Wait for the page to load


print("Waiting for message box...")
wait = WebDriverWait(driver, 15)

try:
	message_box = wait.until(EC.presence_of_element_located(
		(By.CSS_SELECTOR, 'div[contenteditable="true"][aria-placeholder="Message..."]')
	))
	message_box.click()
except Exception as e:
	print("Could not find message box:", e)
	driver.quit()
	exit()

print("Starting fake typing loop...")
while True:
	try:
		# Simulate partial typing
		num_chars = random.randint(1, len(TYPING_PHRASE))
		for char in TYPING_PHRASE[:num_chars]:
			message_box.send_keys(char)
			time.sleep(random.uniform(0.1, 0.3))  # Human-like typing

		time.sleep(random.uniform(1, 2))  # Pause

		# Simulate deleting
		for _ in range(num_chars):
			message_box.send_keys(Keys.BACKSPACE)
			time.sleep(0.1)

		# Random delay between loops
	except Exception as e:
		print("Error during typing loop:", e)
		break