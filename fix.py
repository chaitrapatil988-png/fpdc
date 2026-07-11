import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the specific columns inside dv-patient-profile to be height: 100%
html = re.sub(
    r'(<div id="dv-patient-profile".*?<div class="dash-grid">\s*)<div style="display:flex; flex-direction:column; gap:24px;">', 
    r'\g<1><div style="display:flex; flex-direction:column; gap:24px; height: 100%;">', 
    html, flags=re.DOTALL
)

# Second column in that same grid
html = re.sub(
    r'(<div id="dv-patient-profile".*?<div class="dash-grid">.*?<div style="display:flex; flex-direction:column; gap:24px; height: 100%;">.*?</div>\s*)<div style="display:flex; flex-direction:column; gap:24px;">', 
    r'\g<1><div style="display:flex; flex-direction:column; gap:24px; height: 100%;">', 
    html, flags=re.DOTALL
)

# Now add flex: 1 to the 4 panels
old_panel_pi = '<!-- Personal Information Panel -->\n              <div class="panel">'
new_panel_pi = '<!-- Personal Information Panel -->\n              <div class="panel" style="flex: 1;">'

old_panel_mh = '<!-- Medical History Panel -->\n              <div class="panel">'
new_panel_mh = '<!-- Medical History Panel -->\n              <div class="panel" style="flex: 1;">'

old_panel_id = '<!-- Insurance Details -->\n              <div class="panel">'
new_panel_id = '<!-- Insurance Details -->\n              <div class="panel" style="flex: 1;">'

old_panel_cp = '<!-- Care Providers & Pharmacy -->\n              <div class="panel">'
new_panel_cp = '<!-- Care Providers & Pharmacy -->\n              <div class="panel" style="flex: 1;">'

html = html.replace(old_panel_pi, new_panel_pi)
html = html.replace(old_panel_mh, new_panel_mh)
html = html.replace(old_panel_id, new_panel_id)
html = html.replace(old_panel_cp, new_panel_cp)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Done!')
