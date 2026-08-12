import os

files = ['blog.html', 'contact.html', 'gallery.html', 'services.html']

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'onclick="document.getElementById(\'mobileNav\').classList.toggle' not in content[:content.find('</nav>')]:
        content = content.replace('</nav>', '  <div class="xl:hidden flex items-center"><span class="material-symbols-outlined text-primary dark:text-primary-fixed text-[28px] cursor-pointer ml-2" onclick="document.getElementById(\'mobileNav\').classList.toggle(\'translate-x-full\')">menu</span></div>\n</nav>')

    content = content.replace('<div class="hidden md:flex items-center gap-8">', '<div class="hidden xl:flex items-center gap-8">')
    content = content.replace('<div class="hidden md:flex items-center gap-4">', '<div class="hidden xl:flex items-center gap-4">')
    content = content.replace('<ul class="hidden md:flex', '<ul class="hidden xl:flex')
    content = content.replace('<div class="hidden md:flex flex justify-between', '<div class="flex justify-between')
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
