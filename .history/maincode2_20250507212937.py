def extract_images(driver, limit=5):
	image_data_list = []
	image_elements = driver.find_elements(By.CLASS_NAME, "mNsIhb")

	for i in range(min(limit, len(image_elements))):
		try:
			image_elements[i].click()
			high_quality_image = WebDriverWait(driver, 10).until(
				EC.presence_of_element_located((By.CSS_SELECTOR, ".sFlh5c.FyHeAf.iPVvYb"))
			)
			src = high_quality_image.get_attribute("src")

			image_data_list.append({"image_index": i, "src": src})
			print(f"✅ Extracted high-quality image {i + 1}: {src}")

			time.sleep(1)
			driver.execute_script("document.body.click()")
			time.sleep(1)

		except Exception as e:
			try:
				# Try getting the src of the thumbnail in case the high-quality failed
				fallback_src = image_elements[i].get_attribute("src") or "No src found"
			except:
				fallback_src = "Unavailable"

			print(f"⚠️ Error extracting image {i + 1}")
			print(f"🔗 Tried link: {fallback_src}")
			continue

	return image_data_list
