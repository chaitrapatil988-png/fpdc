import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the 6-step card styles to make them look more attractive
old_card_style = 'class="card-hover-fx" style="background: var(--porcelain-dim); border: 1px solid var(--line); border-radius: 24px; padding: 32px; text-align: center;"'
new_card_style = 'class="card-hover-fx step-card" style="background: #ffffff; border: 1px solid rgba(0,0,0,0.04); border-radius: 24px; padding: 40px 32px; text-align: center; box-shadow: 0 16px 40px rgba(0,0,0,0.04); transition: transform 0.3s ease, box-shadow 0.3s ease;"'
content = content.replace(old_card_style, new_card_style)

# Replace the 6-step image container styles
old_img_container = 'style="width: 140px; height: 140px; margin: 0 auto 24px; border-radius: 50%; overflow: hidden; background: rgba(255, 255, 255, 0.1); border: 2px solid rgba(255, 255, 255, 0.05); box-shadow: 0 10px 20px rgba(0,0,0,0.05);"'
new_img_container = 'class="step-img-box" style="width: 160px; height: 160px; margin: 0 auto 28px; border-radius: 50%; overflow: hidden; background: #fff; border: 6px solid var(--porcelain); box-shadow: 0 20px 40px rgba(22,48,46,0.12); position: relative;"'
content = content.replace(old_img_container, new_img_container)

# Add class to the images inside for hover scaling
old_img_tag = 'style="width: 100%; height: 100%; object-fit: cover;"'
new_img_tag = 'class="step-img" style="width: 100%; height: 100%; object-fit: cover; transition: transform 0.5s ease;"'
# To be safe, only replace it in the 6-step section. I'll just regex replace it inside the step_img_box.
content = re.sub(r'(<img src="assets/step\d.*?webp".*?)style="width: 100%; height: 100%; object-fit: cover;"', r'\1' + new_img_tag, content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
