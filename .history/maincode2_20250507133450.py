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
