import re
import base64
import os

def extract_base64_images(md_file_path):
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    pattern = r'!\[image\]\(data:image/png;base64,([A-Za-z0-9+/=]+)\)'
    matches = re.findall(pattern, content)
    
    output_dir = 'extracted_images'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    existing_files = [f for f in os.listdir(output_dir) if f.startswith('image_') and f.endswith('.png')]
    max_num = 0
    for f in existing_files:
        try:
            num = int(f.split('_')[1].split('.')[0])
            if num > max_num:
                max_num = num
        except:
            pass
    
    for i, base64_data in enumerate(matches):
        try:
            image_data = base64.b64decode(base64_data)
            filename = f'image_{max_num + i + 1}.png'
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, 'wb') as f:
                f.write(image_data)
            
            print(f'Successfully saved: {filename}')
        except Exception as e:
            print(f'Error saving image_{max_num + i + 1}: {e}')
    
    print(f'\nTotal {len(matches)} images extracted and saved to {output_dir}/')

if __name__ == '__main__':
    md_file = 'README.md'
    extract_base64_images(md_file)