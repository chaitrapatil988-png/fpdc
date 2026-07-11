import glob

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'stackly_logo1.webp' in content:
        content = content.replace('stackly_logo1.webp', 'stackly_logo.webp')
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print('Logo updated across all HTML files!')
