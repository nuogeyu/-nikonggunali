import re
import base64
import os

with open('README.md', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = r'data:image/png;base64,([A-Za-z0-9+/=]+)'
matches = re.findall(pattern, content)

output_dir = 'extracted_images'
os.makedirs(output_dir, exist_ok=True)

for i, b64_data in enumerate(matches, 1):
    try:
        image_data = base64.b64decode(b64_data)
        filename = os.path.join(output_dir, f'image_{i}.png')
        with open(filename, 'wb') as f:
            f.write(image_data)
        print(f'已提取: {filename}')
    except Exception as e:
        print(f'提取第 {i} 张图片失败: {e}')

print(f'\n共提取了 {len(matches)} 张图片到 {output_dir} 目录')
