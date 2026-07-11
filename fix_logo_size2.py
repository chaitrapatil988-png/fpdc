import glob

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('height: 48px;', 'height: 72px;')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

# Fix mobile in style.css
with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

css = css.replace('height: 36px !important;', 'height: 48px !important;')
css = css.replace('max-width: 140px !important;', 'max-width: 180px !important;')

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print('Increased logo sizes to medium')
