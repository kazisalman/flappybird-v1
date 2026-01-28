import base64
import os

html_path = 'f:/antigravity/index.html'
img_path = 'f:/antigravity/bird.png'

with open(img_path, 'rb') as f:
    img_data = base64.b64encode(f.read()).decode('utf-8')

with open(html_path, 'r') as f:
    content = f.read()

# I will replace the fetch block with a direct image assignment
start_marker = "fetch('bird.png')"
end_marker = "});"

# Find the block and replace it
import re
pattern = r"fetch\('bird\.png'\).*?\}\);"
replacement = f"const img = new Image(); img.onload = () => {{ this.birdImg = img; }}; img.src = 'data:image/png;base64,{img_data}';"
new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open(html_path, 'w') as f:
    f.write(new_content)
