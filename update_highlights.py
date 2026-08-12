import os

files = [f for f in os.listdir('.') if f.endswith('.html')]

# Standard desktop nav classes
desktop_inactive = 'text-on-surface-variant dark:text-surface-variant hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200'
desktop_active = 'text-secondary font-bold border-b-2 border-secondary pb-1 hover:text-secondary transition-colors font-label-md text-label-md cursor-pointer hover:scale-105 active:scale-95 duration-200'

# Standard mobile nav classes
mobile_inactive = 'flex items-center gap-4 text-on-surface-variant dark:text-surface-variant px-4 py-3 hover:bg-surface-container-high dark:bg-inverse-surface dark:hover:bg-primary-container transition-colors duration-200 ease-in-out'
mobile_active = 'flex items-center gap-4 bg-secondary-container dark:bg-secondary text-on-secondary-container dark:text-on-secondary rounded-lg px-4 py-3 transition-all duration-200 ease-in-out'

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    content = content.replace('class="' + desktop_active + '"', 'class="' + desktop_inactive + '"')
    
    target = f'class="{desktop_inactive}" href="{f}"'
    replacement = f'class="{desktop_active}" href="{f}"'
    content = content.replace(target, replacement)
    
    content = content.replace('class="' + mobile_active + '"', 'class="' + mobile_inactive + '"')
    
    target_mobile = f'class="{mobile_inactive}" href="{f}"'
    replacement_mobile = f'class="{mobile_active}" href="{f}"'
    content = content.replace(target_mobile, replacement_mobile)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
    
    print(f'Updated {f}')
