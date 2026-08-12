import os
import re

for filename in os.listdir('.'):
    if not filename.endswith('.html'): continue

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update nav tag
    nav_match = re.search(r'<nav[^>]+>', content)
    if nav_match:
        nav_tag = nav_match.group(0)
        new_nav_tag = re.sub(r'\bhidden (lg|md):(flex|block)\b', '', nav_tag)
        content = content.replace(nav_tag, new_nav_tag, 1)

    # 2. Update UL/DIV wrappers for links
    content = content.replace('<ul class="flex items-center gap-gutter">', '<ul class="hidden xl:flex items-center gap-gutter">')
    content = content.replace('<ul class="flex gap-gutter items-center">', '<ul class="hidden xl:flex gap-gutter items-center">')
    content = content.replace('<ul class="flex items-center gap-8">', '<ul class="hidden xl:flex items-center gap-8">')
    content = content.replace('<div class="hidden lg:flex gap-gutter">', '<div class="hidden xl:flex gap-gutter">')

    # 3. Hamburger icon triggers
    content = content.replace('lg:hidden cursor-pointer ml-2" onclick="document.getElementById(\'mobileNav\')', 'xl:hidden cursor-pointer ml-2" onclick="document.getElementById(\'mobileNav\')')
    content = content.replace('md:hidden cursor-pointer ml-2" onclick="document.getElementById(\'mobileNav\')', 'xl:hidden cursor-pointer ml-2" onclick="document.getElementById(\'mobileNav\')')
    
    # 4. Top nav extra icons
    content = re.sub(r'\bhidden lg:block material-symbols-outlined\b', 'hidden xl:block material-symbols-outlined', content)
    content = re.sub(r'\bhidden md:block material-symbols-outlined\b', 'hidden xl:block material-symbols-outlined', content)

    # 5. Remove any secondary <header> entirely if present
    content = re.sub(r'<!-- Mobile Header.*?</header>', '', content, flags=re.DOTALL)
    
    # 6. Mobile Nav drawer container
    content = content.replace('<div class="lg:hidden fixed right-0 top-0', '<div class="xl:hidden fixed right-0 top-0')
    content = content.replace('<div class="md:hidden fixed right-0 top-0', '<div class="xl:hidden fixed right-0 top-0')

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print("Breakpoints updated to xl successfully!")
