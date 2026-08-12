import os
import re

for filename in os.listdir('.'):
    if not filename.endswith('.html'): continue

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Hide top nav icons on lg
    content = re.sub(
        r'<span class="material-symbols-outlined ([^>]+)" data-icon="light_mode">',
        r'<span class="hidden lg:block material-symbols-outlined \1" data-icon="light_mode">',
        content
    )
    content = re.sub(
        r'<span class="material-symbols-outlined ([^>]+)" data-action="toggle_rtl"',
        r'<span class="hidden lg:block material-symbols-outlined \1" data-action="toggle_rtl"',
        content
    )

    # 2. Add icons to mobileNav
    mobile_nav_add = '''<div class="flex justify-around mt-stack-md pt-stack-md border-t border-outline-variant/20">
<a class="flex flex-col items-center text-on-surface-variant dark:text-surface-variant cursor-pointer" data-icon="light_mode">
<span class="material-symbols-outlined">light_mode</span>
<span class="text-xs mt-1">Theme</span>
</a>
<a class="flex flex-col items-center text-on-surface-variant dark:text-surface-variant cursor-pointer" data-action="toggle_rtl" title="Toggle RTL">
<span class="material-symbols-outlined">translate</span>
<span class="text-xs mt-1">Lang</span>
</a>'''
    
    content = content.replace('<div class="flex justify-around mt-stack-md pt-stack-md border-t border-outline-variant/20">', mobile_nav_add)

    # 3. Update theme toggle script
    theme_script_old = '''    const themeToggleBtn = document.querySelector('[data-icon="light_mode"]');
    const html = document.documentElement;
    if (localStorage.theme === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
        html.classList.add('dark');
    } else {
        html.classList.remove('dark');
    }

    if(themeToggleBtn) {
        themeToggleBtn.addEventListener('click', function() {
            html.classList.toggle('dark');
            if (html.classList.contains('dark')) {
                localStorage.theme = 'dark';
            } else {
                localStorage.theme = 'light';
            }
        });
    }'''

    theme_script_new = '''    const themeToggleBtns = document.querySelectorAll('[data-icon="light_mode"]');
    const html = document.documentElement;
    if (localStorage.theme === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
        html.classList.add('dark');
    } else {
        html.classList.remove('dark');
    }

    themeToggleBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            html.classList.toggle('dark');
            if (html.classList.contains('dark')) {
                localStorage.theme = 'dark';
            } else {
                localStorage.theme = 'light';
            }
        });
    });'''
    content = content.replace(theme_script_old, theme_script_new)

    # 4. Update RTL toggle script
    rtl_script_old = '''    const rtlToggleBtn = document.querySelector('[data-action="toggle_rtl"]');
    if (localStorage.rtl === 'true') {
        document.documentElement.dir = 'rtl';
    } else {
        document.documentElement.dir = 'ltr';
    }

    if(rtlToggleBtn) {
        rtlToggleBtn.addEventListener('click', function() {
            if (document.documentElement.dir === 'rtl') {
                document.documentElement.dir = 'ltr';
                localStorage.rtl = 'false';
            } else {
                document.documentElement.dir = 'rtl';
                localStorage.rtl = 'true';
            }
        });
    }'''

    rtl_script_new = '''    const rtlToggleBtns = document.querySelectorAll('[data-action="toggle_rtl"]');
    if (localStorage.rtl === 'true') {
        document.documentElement.dir = 'rtl';
    } else {
        document.documentElement.dir = 'ltr';
    }

    rtlToggleBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            if (document.documentElement.dir === 'rtl') {
                document.documentElement.dir = 'ltr';
                localStorage.rtl = 'false';
            } else {
                document.documentElement.dir = 'rtl';
                localStorage.rtl = 'true';
            }
        });
    });'''
    content = content.replace(rtl_script_old, rtl_script_new)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
