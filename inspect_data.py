import requests
import re

url = "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
html = requests.get(url).text
text = re.findall(r'([A-Za-z0-9 ]),\s*(-?\d+),\s*(-?\d+)', html)
coords = [(int(x), int(y), ch) for ch, x, y in text]

print(f"Total coordinates found: {len(coords)}")
print(f"\nFirst 10 coordinates:")
for i, coord in enumerate(coords[:10]):
    print(f"  {i+1}. x={coord[0]}, y={coord[1]}, char='{coord[2]}'")

if coords:
    min_x = min(x for x, _, _ in coords)
    max_x = max(x for x, _, _ in coords)
    min_y = min(y for _, y, _ in coords)
    max_y = max(y for _, y, _ in coords)
    
    print(f"\nCoordinate ranges:")
    print(f"  X: {min_x} to {max_x} (width: {max_x - min_x + 1})")
    print(f"  Y: {min_y} to {max_y} (height: {max_y - min_y + 1})")
    print(f"  Grid size would be: {(max_x - min_x + 1) * (max_y - min_y + 1):,} cells")
