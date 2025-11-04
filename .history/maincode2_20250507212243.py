import requests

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
