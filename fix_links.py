with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('<a class="btn btn-ghost" href="login.html">Log In</a>', '<a class="btn btn-ghost" href="login.html" onclick="window.location.href=\'login.html\';">Log In</a>')
html = html.replace('<a class="btn btn-primary" href="signup.html">Create Account</a>', '<a class="btn btn-primary" href="signup.html" onclick="window.location.href=\'signup.html\';">Create Account</a>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Fixed links in index.html')
