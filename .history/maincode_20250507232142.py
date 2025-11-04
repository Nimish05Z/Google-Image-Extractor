import requests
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


def setup_driver(profile=None, headless=False):
	profiles_dir = os.path.abspath("./Chrome Profiles")
	user_data_dir = os.path.join(profiles_dir, profile)

	options = webdriver.ChromeOptions()
	if profile:
		options.add_argument(f"--user-data-dir={user_data_dir}")
	if headless:
		options.add_argument("--headless=new")

	driver_path = ChromeDriverManager().install()
	if driver_path:
		driver_name = driver_path.split("/")[-1]
		if driver_name != "chromedriver":
			driver_path = "/".join(driver_path.split("/")[:-1] + ["chromedriver.exe"])
			os.chmod(driver_path, 0o755)

	driver = webdriver.Chrome(service=Service(driver_path), options=options)
	return driver

def extract_images(driver, limit=5):
	image_data_list = []
	image_elements = driver.find_elements(By.CLASS_NAME, "mNsIhb")
	total_found = len(image_elements)

	success_count = 0
	current_index = 0

	while success_count < limit and current_index < total_found:
	# for i in range(min(limit, len(image_elements))):
		try:
			image_elements[current_index].click()
			high_quality_image = WebDriverWait(driver, 10).until(
				EC.presence_of_element_located((By.CSS_SELECTOR, ".sFlh5c.FyHeAf.iPVvYb"))
			)
			src = high_quality_image.get_attribute("src")

			if src and not src.startswith("data:"):
				image_data_list.append({"image_index": current_index, "src": src})
				success_count += 1
				print(f"✅ Extracted high-quality image {success_count}: {src}")
			else:
				print(f"⚠️ Invalid image src at index {current_index}")

			time.sleep(1)
			driver.execute_script("document.body.click()")
			time.sleep(1)

		except Exception as e:
			try:
				fallback_src = image_elements[current_index].get_attribute("src") or "No src found"
			except:
				fallback_src = "Unavailable"
			print(f"⚠️ Error extracting image at index {current_index}")
			print(f"🔗 Tried link: {fallback_src}")

		current_index += 1

	if success_count < limit:
		print(f"⚠️ Only {success_count} images were successfully extracted out of {limit} requested.")

	return image_data_list


def save_json(data, query):
	safe_name = "".join(c for c in query if c.isalnum() or c in " _-").rstrip().replace(" ", "_")
	folder_path = os.path.join("Data", safe_name)
	os.makedirs(folder_path, exist_ok=True)

	filename = os.path.join(folder_path, f"{safe_name}_images.json")
	with open(filename, "w", encoding="utf-8") as f:
		json.dump(data, f, indent=4, ensure_ascii=False)
	print(f"📁 Saved {len(data)} image URLs to '{filename}'")

def scroll_to_load_more(driver, scrolls=5):
	for _ in range(scrolls):
		driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
		time.sleep(1)

def download_images(data, query):
	safe_name = "".join(c for c in query if c.isalnum() or c in " _-").rstrip().replace(" ", "_")
	folder_path = os.path.join("Data", safe_name)
	os.makedirs(folder_path, exist_ok=True)

	for img in data:
		url = img.get("src")
		index = img.get("image_index")
		if url and url.startswith("http"):
			try:
				response = requests.get(url, timeout=10)
				ext = url.split(".")[-1].split("?")[0]
				ext = ext if len(ext) <= 5 else "jpg"  # Fallback if extension is too long
				filename = os.path.join(folder_path, f"image_{index + 1}.{ext}")
				with open(filename, "wb") as f:
					f.write(response.content)
				print(f"🖼️ Saved image {index + 1} to '{filename}'")
			except Exception as e:
				print(f"⚠️ Failed to download image {index + 1}: {e}")

def main():
	print("📸 Google Image Extractor")

	# List of queries (can be empty or populated)
	query_array = ["cat", "dog"]


	# if query_array is empty, prompt for input
	if not query_array:
		print("❌ No queries provided. Please enter a search query.")
		query = input("🔍 Enter your search query: ").strip()
		if not query:
			print("❌ Query is empty.")
			return
		query_array = [query]  # wrap in list

	try:
		image_limit = int(input("🔢 How many images do you want? (default 5): ").strip())
	except ValueError:
		image_limit = 5

	headless = input("💻 Run in headless mode? (y/n): ").strip().lower() == "y"

	# ✅ Fixed default logic for download choice
	download_input = input("⬇️ Do you want to download the images as well? (y/n, default y): ").strip().lower()
	download_images_choice = download_input == "y" if download_input else True

	profile = select_chrome_profile()
	driver = setup_driver(profile, headless)

	try:
		for query in query_array:
			print(f"\n🔍 Processing query: {query}")
			search_url = f"https://www.google.com/search?tbm=isch&q={query.replace(' ', '+')}"
			driver.get(search_url)

			WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "mNsIhb")))

			scroll_times = image_limit // 100
			# ✅ Scroll to load more images
			if scroll_times > 0:
				scroll_to_load_more(driver, scrolls=scroll_times)

			image_data = extract_images(driver, limit=image_limit)
			save_json(image_data, query)

			if download_images_choice:
				download_images(image_data, query)

	except Exception as e:
		print(f"❌ Error: {e}")
	finally:
		driver.quit()


if __name__ == "__main__":
	main()
