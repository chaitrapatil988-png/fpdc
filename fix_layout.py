import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Fix 1: Make the 3 stat-cards in dr-schedule space-between so they stretch to match the left column
pattern1 = r'<div style="display:flex; flex-direction:column; gap:16px;">\s*<div class="stat-card" style="margin:0; background:var\(--surface\);">'
html = re.sub(pattern1, r'<div style="display:flex; flex-direction:column; justify-content:space-between; height:100%;">\n              <div class="stat-card" style="margin:0; background:var(--surface);">', html, count=1)

# Fix 2: Remove the empty right column gap in dr-earnings by removing the dash-grid around the Monthly Breakdown
pattern2 = r'<div class="dash-grid">\s*<div class="panel">\s*<h3 style="margin-bottom:16px;">Monthly Breakdown</h3>'
html = re.sub(pattern2, r'<div class="panel">\n              <h3 style="margin-bottom:16px;">Monthly Breakdown</h3>', html)

# But wait, removing the <div class="dash-grid"> means there's an extra closing </div> further down.
# Let's find where that dash-grid closes. It closes right after the Monthly Breakdown panel.
# Let's just do a specific replacement.
