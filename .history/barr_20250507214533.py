def main():
	print("📸 Google Image Extractor")

	query = input("🔍 Enter your search query: ").strip()
	if not query:
		print("❌ Query is empty.")
		return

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
		search_url = f"https://www.google.com/search?tbm=isch&q={query.replace(' ', '+')}"
		driver.get(search_url)

		WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "mNsIhb")))

		# ✅ Scroll to load more images
		scroll_to_load_more(driver, scrolls=5)

		image_data = extract_images(driver, limit=image_limit)
		save_json(image_data, query)

		if download_images_choice:
			download_images(image_data, query)

	except Exception as e:
		print(f"❌ Error: {e}")
	finally:
		driver.quit()
