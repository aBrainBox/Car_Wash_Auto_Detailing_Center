import os

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        login_link = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="signup.html">Login</a>\n'
        login_link_no_newline = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="signup.html">Login</a>'
        
        if login_link in content:
            content = content.replace(login_link, '')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Removed from {filename}")
        elif login_link_no_newline in content:
            content = content.replace(login_link_no_newline, '')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Removed from {filename}")
