def extract_images(driver, limit=5):
	image_data_list = []
	image_elements = driver.find_elements(By.CLASS_NAME, "mNsIhb")
	total_found = len(image_elements)

	success_count = 0
	current_index = 0

	while success_count < limit and current_index < total_found:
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
