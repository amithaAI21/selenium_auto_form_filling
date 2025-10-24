
import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# ---------- Load data from JSON ----------
with open("details.json", "r") as f:
    answers = json.load(f)

# ---------- Validation of the form ----------
mandatory_fields = ["Full name", "Contact Number", "Email ID", "Full Address", "Pin Code", "Date_of_Birth", "Gender", "Type this code"]

for field in mandatory_fields:
    if field not in answers or not answers[field].strip():
        raise ValueError(f"Field '{field}' is mandatory and missing in JSON.")

# ----------- checking 10 digits in contact number -------------
contact_num = answers["Contact Number"]
if not (contact_num.isdigit() and len(contact_num) == 10):
    raise ValueError("Contact Number must be exactly 10 digits.")

# ---------- Setup Selenium ----------
options = Options()
options.add_argument("--start-maximized")
service = Service(r"webdriver\chromedriver.exe") # path of driver
driver = webdriver.Chrome(service=service, options=options)

 # wait for form to load
# ---------- Fetch URL from JSON ----------
url = answers.get("url")
if not url:
    raise ValueError("Form_URL is missing in JSON!")
driver.get(url)
time.sleep(5)

# ---------- XPaths for all fields ----------
xpaths = {
    "Full name": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input",
    "Contact Number": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input",
    "Email ID": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input",
    "Full Address": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div[1]/div[2]/textarea",
    "Pin Code": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[5]/div/div/div[2]/div/div[1]/div/div[1]/input",
    "Date_of_Birth": "//input[@type='date']",
    "Gender": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[7]/div/div/div[2]/div/div[1]/div/div[1]/input",
    "Type this code": "/html/body/div/div[2]/form/div[2]/div/div[2]/div[8]/div/div/div[2]/div/div[1]/div/div[1]/input"
}

# ---------- Fill the form ----------
for field, path in xpaths.items():
    try:
        element = driver.find_element(By.XPATH, path)
        value = answers[field]
        if field == "Date_of_Birth":
            # Ensure YYYY-MM-DD format
            element.send_keys(value)
        else:
            element.send_keys(value)
        print(f"Filled: {field} is {value}")
        time.sleep(3)
    except Exception as e:
        print(f"Could not fill {field}: {e}")

driver.save_screenshot("form_screenshot.png")
print("Screenshot saved as form.png")

# ---------- Submit the form ----------
try:
    submit_button = driver.find_element(By.XPATH, '/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    submit_button.click()
    print("Form submitted successfully.")
except Exception as e:
    print(f"Submit failed: {e}")

time.sleep(3)

# ---------- Screenshot ----------
driver.save_screenshot("confirmation.png")
print("Screenshot saved as confirmation.png")

driver.quit()
