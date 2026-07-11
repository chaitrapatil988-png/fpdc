import glob

files = ['index.html', 'about.html', 'services.html', 'pricing.html', 'contact.html', 'dashboard.html']

old_style = 'style="height: 96px; width: auto; object-fit: contain; filter: brightness(0);"'
new_style = 'style="height: 120px; width: auto; object-fit: contain; object-position: left center; filter: brightness(0);"'

# Dashboard might have a slightly different logo string or no filter brightness
old_dash_style = 'style="height: 96px; width: auto; object-fit: contain;"'
new_dash_style = 'style="height: 120px; width: auto; object-fit: contain; object-position: left center;"'

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    html = html.replace(old_style, new_style)
    html = html.replace(old_dash_style, new_dash_style)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
print('Updated desktop logo sizes')
