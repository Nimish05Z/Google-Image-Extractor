import os
import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def select_chrome_profile():
	profiles_dir = os.path.abspath("./Chrome Profiles")
	if not os.path.exists(profiles_dir):
		return None

	available_profiles = [name for name in os.listdir(profiles_dir) if os.path.isdir(os.path.join(profiles_dir, name))]
	if not available_profiles:
		return None

	print("Available Chrome profiles:")
	for i, name in enumerate(available_profiles):
		print(f"{i+1}. {name}")

	choice = input("Enter profile number to use (default 1): ").strip()
	selected_profile = available_profiles[int(choice) - 1] if choice.isdigit() and 0 < int(choice) <= len(available_profiles) else available_profiles[0]
	print(f"✅ Using Chrome profile: {selected_profile}")

	return selected_profile


def setup_driver(profile=None):
	profiles_dir = os.path.abspath("./Chrome Profiles")
	user_data_dir = os.path.join(profiles_dir, profile)
	options = webdriver.ChromeOptions()
	if profile:
		options.add_argument(f"--user-data-dir={user_data_dir}")
	driver_path = ChromeDriverManager().install()
	if driver_path:
		driver_name = driver_path.split("/")[-1]
		if driver_name != "chromedriver":
			driver_path = "/".join(driver_path.split("/")[:-1] + ["chromedriver.exe"])
			os.chmod(driver_path, 0o755)
	driver = webdriver.Chrome(service=Service(driver_path), options=options)
	return driver


def scroll_page(driver, times=3):
	for _ in range(times):
		driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
		time.sleep(2)


