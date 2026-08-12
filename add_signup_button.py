import os

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Remove the text link "Sign Up" from the desktop nav
        old_signup_link = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="register.html">Sign Up</a>\n'
        old_signup_link_no_newline = '<a class="text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200" href="register.html">Sign Up</a>'
        
        content = content.replace(old_signup_link, '')
        content = content.replace(old_signup_link_no_newline, '')
        
        # 2. Add the button to the flex container on the right
        button_html = '<a href="register.html" class="hidden sm:block bg-secondary text-on-secondary px-4 py-2 rounded font-label-md text-label-md hover:scale-105 transition-transform duration-200 shadow-[0_0_15px_rgba(0,105,113,0.3)]">Sign Up</a>\n'
        
        # We need to make sure we don't add it twice
        if button_html not in content:
            # We want to add it right after <div class="flex items-center gap-4">
            target_div = '<div class="flex items-center gap-4">\n'
            replacement = f'<div class="flex items-center gap-4">\n{button_html}'
            
            if target_div in content:
                content = content.replace(target_div, replacement, 1) # replace first occurrence (desktop nav)
            else:
                target_div_no_newline = '<div class="flex items-center gap-4">'
                replacement_no_newline = f'<div class="flex items-center gap-4">\n{button_html}'
                content = content.replace(target_div_no_newline, replacement_no_newline, 1)

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")
