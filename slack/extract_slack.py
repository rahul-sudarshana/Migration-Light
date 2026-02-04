import json
from bs4 import BeautifulSoup

INPUT_HTML = "/Users/rahulmariyappagoudar/Desktop/slack/slack_rendered.html"
OUTPUT_JSON = "slack_scraped.json"

def extract_element_info(tag):
    return {
        "tag": tag.name,
        "id": tag.get("id"),
        "class": tag.get("class"),
        "attributes": {k: v for k, v in tag.attrs.items() if k not in ["class", "id"]}
    }

def build_dom_tree(tag, depth=0):
    indent = "  " * depth
    class_part = f" class='{ ' '.join(tag.get('class')) }'" if tag.get('class') else ""
    id_part = f" id='{tag.get('id')}'" if tag.get('id') else ""
    print(f"{indent}<{tag.name}{id_part}{class_part}>")
    for child in tag.find_all(recursive=False):
        if isinstance(child, str): continue
        build_dom_tree(child, depth + 1)

# Load the saved HTML
with open(INPUT_HTML, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# Extract element data
all_elements = []
for tag in soup.find_all(True):
    all_elements.append(extract_element_info(tag))

# Save to JSON
with open(OUTPUT_JSON, "w", encoding="utf-8") as out:
    json.dump(all_elements, out, indent=2, ensure_ascii=False)

print(f"✅ Extracted {len(all_elements)} elements and saved to {OUTPUT_JSON}")

# Optional: Display DOM Tree
print("\n🧱 DOM Structure (tree):\n")
build_dom_tree(soup.body or soup)
