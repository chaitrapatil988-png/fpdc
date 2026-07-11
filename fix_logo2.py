import glob

files = ['index.html', 'about.html', 'services.html', 'pricing.html', 'contact.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    old_str = 'style="height: 150px; width: auto; object-fit: contain; filter: brightness(0);"'
    new_str = 'style="height: 96px; width: auto; object-fit: contain; filter: brightness(0);"'
    
    html = html.replace(old_str, new_str)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)

print('Reduced laptop logo to 96px')
