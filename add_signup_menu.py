import os

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if already added to desktop nav
        login_link = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="signup.html">Login</a>'
        signup_link = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="register.html">Sign Up</a>'
        
        if login_link in content and signup_link in content:
            print(f"Already updated {filename}")
            continue
            
        contact_link = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="contact.html">Contact</a>'
        
        replacement = f'{contact_link}\n{login_link}\n{signup_link}'
        
        if contact_link in content:
            content = content.replace(contact_link, replacement, 1) # replace first occurrence (desktop nav)
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Updated {filename}")
