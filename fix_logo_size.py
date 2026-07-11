import glob

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('height: 120px;', 'height: 48px;')
    # Dashboard has some other specific heights we might want to check
    content = content.replace('height: 160px;', 'height: 48px;')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

# Fix mobile in style.css
with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

css = css.replace('height: 64px !important;', 'height: 36px !important;')
css = css.replace('max-width: 220px !important;', 'max-width: 140px !important;')

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print('Resized logos to proper dimensions')
