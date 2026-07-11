import glob

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('stackly_logo.webp', 'stackly_log1.png')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print('Updated all HTML files to use stackly_log1.png')
