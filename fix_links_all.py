import glob

files = ['about.html', 'services.html', 'pricing.html', 'contact.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    html = html.replace('<a class="btn btn-ghost" href="login.html">Log In</a>', '<a class="btn btn-ghost" href="login.html" onclick="window.location.href=\'login.html\';">Log In</a>')
    html = html.replace('<a class="btn btn-primary" href="signup.html">Create Account</a>', '<a class="btn btn-primary" href="signup.html" onclick="window.location.href=\'signup.html\';">Create Account</a>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
print('Fixed links in all other html files')
