import re
import base64
import os

def extract_base64_images(md_file_path):
    # 读取Markdown文件内容
    with open(md_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 匹配Base64图片格式：![image](data:image/png;base64,...)
    pattern = r'!\[image\]\(data:image/png;base64,([A-Za-z0-9+/=]+)\)'
    matches = re.findall(pattern, content)
    
    # 创建保存图片的目录
    output_dir = 'extracted_images'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # 保存每个图片
    for i, base64_data in enumerate(matches):
        try:
            # 解码Base64数据
            image_data = base64.b64decode(base64_data)
            
            # 生成文件名
            filename = f'image_{i+1}.png'
            filepath = os.path.join(output_dir, filename)
            
            # 保存为PNG文件
            with open(filepath, 'wb') as f:
                f.write(image_data)
            
            print(f'Successfully saved: {filename}')
        except Exception as e:
            print(f'Error saving image_{i+1}: {e}')
    
    print(f'\nTotal {len(matches)} images extracted and saved to {output_dir}/')

if __name__ == '__main__':
    md_file = '内控管理系统.md'
    extract_base64_images(md_file)