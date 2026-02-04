from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import json
import os

# Output file paths
OUTPUT_JSON = os.path.expanduser("~/Desktop/slack_api_methods.json")
SCREENSHOT_PATH = os.path.expanduser("~/Desktop/slack_methods_page.png")

# Setup headless Chrome
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
driver = webdriver.Chrome(options=options)

# Go to Slack methods page
driver.get("https://api.slack.com/methods")

# Wait for page to load fully
time.sleep(10)

# Save screenshot for debugging
driver.save_screenshot(SCREENSHOT_PATH)
print(f"📸 Screenshot saved to: {SCREENSHOT_PATH}")

# Get all method blocks
method_blocks = driver.find_elements(By.CSS_SELECTOR, "div.apiReferenceFilterableList__listItem")

results = []
for block in method_blocks:
    try:
        link_tag = block.find_element(By.CSS_SELECTOR, "a.apiReferenceFilterableList__listItemLink")
        span_tags = link_tag.find_elements(By.TAG_NAME, "span")
        method_name = "".join(span.text.strip() for span in span_tags)
        href = link_tag.get_attribute("href")

        description_tag = block.find_element(By.CSS_SELECTOR, "span.apiReferenceFilterableList__listItemDescription")
        description = description_tag.text.strip()

        if method_name and href:
            results.append({
                "method": method_name,
                "url": href,
                "description": description
            })
    except Exception as e:
        print(f"⚠️ Skipping block due to: {e}")

# Save to JSON
with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"✅ Saved {len(results)} methods to: {OUTPUT_JSON}")
driver.quit()
