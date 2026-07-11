import glob

files = ['index.html', 'about.html', 'services.html', 'pricing.html', 'contact.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # The current state with onclick
    old_login = '<a class="btn btn-ghost" href="login.html" onclick="window.location.href=\'login.html\';">Log In</a>'
    old_signup = '<a class="btn btn-primary" href="signup.html" onclick="window.location.href=\'signup.html\';">Create Account</a>'
    
    # Also catch the state without onclick just in case some didn't update
    old_login2 = '<a class="btn btn-ghost" href="login.html">Log In</a>'
    old_signup2 = '<a class="btn btn-primary" href="signup.html">Create Account</a>'

    new_login = '<button class="btn btn-ghost" onclick="window.location.href=\'login.html\'" style="font-family: inherit;">Log In</button>'
    new_signup = '<button class="btn btn-primary" onclick="window.location.href=\'signup.html\'" style="font-family: inherit;">Create Account</button>'

    html = html.replace(old_login, new_login)
    html = html.replace(old_signup, new_signup)
    html = html.replace(old_login2, new_login)
    html = html.replace(old_signup2, new_signup)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
print('Replaced a tags with buttons')
