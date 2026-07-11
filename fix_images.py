import sys

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

new_html = html.replace('width: 160px; height: 72px;', 'width: 160px; height: 160px;')

if html != new_html:
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_html)
    print('Updated successfully')
else:
    print('No changes needed or string not found')
