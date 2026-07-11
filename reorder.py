import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_marker = '<div id="dv-pt-profile" class="dash-view">'
end_marker = '<div id="dv-dr-schedule" class="dash-view">'

start_idx = html.find(start_marker)
end_idx = html.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print('Markers not found')
    exit()
    
profile_section = html[start_idx:end_idx]

# Extract the panels.
def extract_panel(section, comment_marker):
    idx = section.find(comment_marker)
    if idx == -1:
        return None
    # find the next panel start
    panel_start = section.find('<div class="panel"', idx)
    # to find the end of the panel, we need to balance the divs.
    div_count = 0
    in_div = False
    i = panel_start
    while i < len(section):
        if section[i:i+4] == '<div':
            div_count += 1
            in_div = True
        elif section[i:i+5] == '</div':
            div_count -= 1
        i += 1
        
        if in_div and div_count == 0:
            return section[idx:i+1] # return from comment to end of div
    return None

p1 = extract_panel(profile_section, '<!-- Personal Information Panel -->')
p2 = extract_panel(profile_section, '<!-- Insurance Details -->')
p3 = extract_panel(profile_section, '<!-- Medical History Panel -->')
p4 = extract_panel(profile_section, '<!-- Care Providers & Pharmacy -->')

# Remove style="flex: 1;" and from the panels if it exists
def clean_panel(p):
    if p:
        p = p.replace('style="flex: 1;"', '')
    return p

p1 = clean_panel(p1)
p2 = clean_panel(p2)
p3 = clean_panel(p3)
p4 = clean_panel(p4)

# Reconstruct the grid
dash_grid_start = profile_section.find('<div class="dash-grid">')
dash_grid_end = dash_grid_start
# balance divs for dash-grid
div_count = 0
in_div = False
i = dash_grid_start
while i < len(profile_section):
    if profile_section[i:i+4] == '<div':
        div_count += 1
        in_div = True
    elif profile_section[i:i+5] == '</div':
        div_count -= 1
    i += 1
    
    if in_div and div_count == 0:
        dash_grid_end = i+1
        break

old_grid = profile_section[dash_grid_start:dash_grid_end]

new_grid = f'''<div class="dash-grid" style="align-items: stretch;">
{p1}
{p2}
{p3}
{p4}
</div>'''

new_profile_section = profile_section.replace(old_grid, new_grid)
html = html[:start_idx] + new_profile_section + html[end_idx:]

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Successfully reordered and flattened the grid!')
