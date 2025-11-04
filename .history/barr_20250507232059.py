def main():
	print("📸 Google Image Extractor")

	# List of queries (can be empty or populated)
	query_array = ["cat", "dog"]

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
