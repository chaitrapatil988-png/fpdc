import glob
import re

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove filter: brightness(0)
    content = content.replace('filter: brightness(0);', '')
    # Remove filter: brightness(0) invert(1);
    content = content.replace('filter: brightness(0) invert(1);', '')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

css = css.replace('filter: brightness(0) invert(1);', '')
css = css.replace('filter: brightness(0);', '')

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print('Removed all logo brightness/invert filters')
