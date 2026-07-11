import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix card background to use theme variables so text is visible
bad_card_style = 'class="card-hover-fx step-card" style="background: #ffffff; border: 1px solid rgba(0,0,0,0.04); border-radius: 24px; padding: 40px 32px; text-align: center; box-shadow: 0 16px 40px rgba(0,0,0,0.04); transition: transform 0.3s ease, box-shadow 0.3s ease;"'
good_card_style = 'class="card-hover-fx step-card" style="background: var(--porcelain-dim); border: 1px solid var(--line); border-radius: 24px; padding: 40px 32px; text-align: center; box-shadow: 0 16px 40px rgba(0,0,0,0.2); transition: transform 0.3s ease, box-shadow 0.3s ease;"'
content = content.replace(bad_card_style, good_card_style)

# Fix image box background to fit the dark theme
bad_img_box = 'class="step-img-box" style="width: 160px; height: 160px; margin: 0 auto 28px; border-radius: 50%; overflow: hidden; background: #fff; border: 6px solid var(--porcelain); box-shadow: 0 20px 40px rgba(22,48,46,0.12); position: relative;"'
good_img_box = 'class="step-img-box" style="width: 160px; height: 160px; margin: 0 auto 28px; border-radius: 50%; overflow: hidden; background: var(--surface); border: 4px solid var(--line); box-shadow: 0 20px 40px rgba(0,0,0,0.3); position: relative;"'
content = content.replace(bad_img_box, good_img_box)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
