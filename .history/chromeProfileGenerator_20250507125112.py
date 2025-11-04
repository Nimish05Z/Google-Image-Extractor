import os
import subprocess
import time

# --------- Config ---------
profileName = "imageExtraction"                  # Unique profile name under this client
basePath = f"./Chrome Profiles/"
chrome_profile_path = os.path.join(basePath, profileName)

# --------- Create Folder if Needed ---------
if os.path.exists(chrome_profile_path):
	print(f"✅ Chrome profile '{profileName}' already exists at path {chrome_profile_path}. Skipping creation.")
else:
	print(f"🚀 Creating new Chrome profile '{profileName}'...")

	# Ensure parent folders exist
	os.makedirs(chrome_profile_path, exist_ok=True)

	# Try common Chrome installation paths
	chrome_paths = [
		r"C:\Program Files\Google\Chrome\Application\chrome.exe",
		r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
	]

	chrome_exe = None
	for path in chrome_paths:
		if os.path.exists(path):
			chrome_exe = path
			break

	if chrome_exe:
		try:
			subprocess.Popen([
				chrome_exe,
				f"--user-data-dir={os.path.abspath(chrome_profile_path)}",
				"--no-first-run",
				"--disable-popup-blocking",
				"--new-window"
			])
			print("🟢 Chrome launched with new profile. Please complete any login or setup manually.")
			print("⏳ Waiting 20 seconds before closing...")
			time.sleep(120)
			print("✅ Setup complete. You can now use this profile folder with Selenium.")
		except Exception as e:
			print(f"❌ Failed to launch Chrome: {e}")
	else:
		print("❌ Chrome executable not found. Please check your Chrome installation path.")
