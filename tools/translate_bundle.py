import json
import re

# Load translations
with open("manager/translations.json", "r", encoding="utf-8") as f:
    translations = json.load(f)

# Load JS bundle
js_path = "manager/dist/assets/index-B7iM18f_.js"
with open(js_path, "r", encoding="utf-8") as f:
    js_content = f.read()

replaced_count = 0

# Sort keys by length descending to prevent substring replacement collision
sorted_keys = sorted(translations.keys(), key=len, reverse=True)

for key in sorted_keys:
    # Match double quoted key
    pattern_double = f'"{re.escape(key)}"'
    # Match single quoted key
    pattern_single = f"'{re.escape(key)}'"

    # We do a simple string replace for stability, but we can also use regex
    double_quoted = f'"{key}"'
    single_quoted = f"'{key}'"

    if double_quoted in js_content:
        js_content = js_content.replace(double_quoted, f'window.__tr({double_quoted})')
        replaced_count += 1
    if single_quoted in js_content:
        js_content = js_content.replace(single_quoted, f'window.__tr({single_quoted})')
        replaced_count += 1

print(f"Total keys replaced in JS bundle: {replaced_count}")

# Save the updated bundle
with open(js_path, "w", encoding="utf-8") as f:
    f.write(js_content)
print("JS bundle updated successfully!")
