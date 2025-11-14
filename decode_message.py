import requests
import re


def decode_message(doc_url: str):
    response = requests.get(doc_url)
    html = response.text

    pattern = (
        r'<td[^>]*><p[^>]*><span[^>]*>(\d+)</span></p></td>'
        r'<td[^>]*><p[^>]*><span[^>]*>([█░])</span></p></td>'
        r'<td[^>]*><p[^>]*><span[^>]*>(\d+)</span>'
    )

    matches = re.findall(pattern, html)

    if not matches:
        return
        pattern = (
            r'<td[^>]*>.*?(\d+).*?</td>\s*'
            r'<td[^>]*>.*?([█░]).*?</td>\s*'
            r'<td[^>]*>.*?(\d+).*?</td>'
        )
        matches = re.findall(pattern, html, re.DOTALL)

    if not matches:
        return

    coords = []
    for x_str, ch, y_str in matches:
        x, y = int(x_str), int(y_str)
        if ch == '█':
            coords.append((x, y, ch))

    if not coords:
        return

    min_x = min(x for x, _, _ in coords)
    max_x = max(x for x, _, _ in coords)
    min_y = min(y for _, y, _ in coords)
    max_y = max(y for _, y, _ in coords)

    width = max_x + 1
    height = max_y + 1
    grid = [[' ' for _ in range(width)] for _ in range(height)]

    for x, y, ch in coords:
        if 0 <= y < height and 0 <= x < width:
            grid[y][x] = ch

    for row in grid:
        print(''.join(row))


decode_message(
    "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
)
