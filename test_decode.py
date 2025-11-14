import requests
import re

def decode_secret_message(url):
    html = requests.get(url).text
    text = re.findall(r'([A-Za-z0-9 ]),\s*(-?\d+),\s*(-?\d+)', html)
    coords = [(int(x), int(y), ch) for ch, x, y in text]
    
    # Find the bounding box
    min_x = min(x for x, _, _ in coords)
    max_x = max(x for x, _, _ in coords)
    min_y = min(y for _, y, _ in coords)
    max_y = max(y for _, y, _ in coords)
    
    # Create grid using offsets from minimum coordinates
    width = max_x - min_x + 1
    height = max_y - min_y + 1
    grid = [[' ' for _ in range(width)] for _ in range(height)]
    
    # Place characters using offsets
    for x, y, ch in coords:
        grid[y - min_y][x - min_x] = ch
    
    # Print the grid
    for row in grid:
        print(''.join(row))

print("Starting to decode...")
decode_secret_message("https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub")
print("Done!")
