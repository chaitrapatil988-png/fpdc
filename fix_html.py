import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# I will find the exact broken spots:
# </div>
#               </
# <!-- Insurance Details -->

html = html.replace('</\n<!-- Insurance Details -->', '</div>\n<!-- Insurance Details -->')
html = html.replace('</\n<!-- Medical History Panel -->', '</div>\n<!-- Medical History Panel -->')
html = html.replace('</\n<!-- Care Providers & Pharmacy -->', '</div>\n<!-- Care Providers & Pharmacy -->')

# Let's also check where the last one ends
# Care providers ends with </ before </div>
html = html.replace('</\n</div>', '</div>\n</div>')

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Fixed broken HTML!')
