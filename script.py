import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Practice Info
m_p = re.search(r'(<!-- Practice Info -->.*?</div>\s*</div>\s*</div>\s*</div>)', html, re.DOTALL)
panel_p = m_p.group(1)

# 2. Notification Preferences
m_n = re.search(r'(<!-- Notification Preferences -->.*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
panel_n = m_n.group(1)

# 3. Integrations
m_i = re.search(r'(<!-- Integrations -->.*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
panel_i = m_i.group(1)

# 4. Working Hours
m_w = re.search(r'(<!-- Working Hours -->.*?</div>\s*</div>\s*</div>)', html, re.DOTALL)
panel_w = m_w.group(1)

new_grid = f'''<div class="dash-grid">
{panel_p}

{panel_i}

{panel_n}

{panel_w}
          </div>'''

# Replace the original dash-grid content in dv-ad-settings
old_grid_match = re.search(r'<div class="dash-grid">\s*<div style="display:flex; flex-direction:column; gap:20px;">\s*<!-- Practice Info -->.*?(?:<!-- Working Hours -->.*?</div>\s*</div>\s*</div>\s*</div>\s*</div>)', html, re.DOTALL)

if old_grid_match:
    new_html = html[:old_grid_match.start()] + new_grid + html[old_grid_match.end():]
    with open('dashboard.html', 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("Success")
else:
    print("Failed to find old grid")
