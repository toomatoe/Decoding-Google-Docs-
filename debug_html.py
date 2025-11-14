import requests
import re

url = "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
response = requests.get(url)
html = response.text

# Look for block characters and their context
block_contexts = re.findall(r'.{50}[█░].{50}', html)
print("Sample contexts with block characters:")
for i, context in enumerate(block_contexts[:5]):
    print(f"\n{i+1}. {repr(context)}")

# Check if there's a table structure
if '<table' in html:
    print("\n\n✓ HTML contains table tags")
    # Find table rows with block characters
    table_rows = re.findall(r'<tr[^>]*>.*?[█░].*?</tr>', html, re.DOTALL)
    print(f"Found {len(table_rows)} table rows with block characters")
    if table_rows:
        print("\nFirst table row:")
        print(table_rows[0][:500])
