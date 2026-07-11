import glob

files = ['index.html', 'about.html', 'services.html', 'pricing.html', 'contact.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # The inline string I wrongly added to all public pages
    old_str = 'style="height: 64px; width: auto; max-width: 220px; object-fit: contain; object-position: left center; filter: brightness(0);"'
    # Increase the desktop laptop view logo size even larger as requested (150px)
    new_str = 'style="height: 150px; width: auto; object-fit: contain; filter: brightness(0);"'
    
    html = html.replace(old_str, new_str)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)

print('Reverted inline styles and increased laptop logo to 150px')
