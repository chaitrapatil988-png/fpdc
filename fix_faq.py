import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the bulky inline styles with cleaner classes for the FAQ items
pattern = r'<div style="border: 1px solid var\(--line\); border-radius: 16px; padding: 24px; cursor: pointer; transition: all 0\.3s ease; background: var\(--surface\);" onmouseover="this\.style\.borderColor=''var\(--coral\)''" onmouseout="this\.style\.borderColor=''var\(--line\)''">'
html = re.sub(pattern, '<div class="faq-accordion" onclick="toggleFaq(this)">', html)

# Replace the H3 inline style
h3_pattern = r'<h3 style="font-family: ''Fraunces'', serif; font-size: clamp\(1rem, 4vw, 1\.25rem\); color: var\(--sea-deep\); margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center;">'
html = re.sub(h3_pattern, '<h3 class="faq-q">', html)

# Replace the P inline style
p_pattern = r'<p style="color: var\(--ink-soft\); line-height: 1\.6; margin: 0;">'
html = re.sub(p_pattern, '<p class="faq-ans">', html)

# Add the JS to the bottom of the body
js = '''
<script>
  function toggleFaq(el) {
    el.classList.toggle('active');
  }
</script>
</body>
'''
html = html.replace('</body>', js)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
