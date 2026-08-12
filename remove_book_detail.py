import os

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        target_string = '<button class="hidden sm:block bg-secondary text-on-secondary px-4 py-2 rounded font-label-md text-label-md hover:scale-105 transition-transform duration-200 shadow-[0_0_15px_rgba(0,105,113,0.3)]">Book Detail</button>\n'
        target_string_no_newline = '<button class="hidden sm:block bg-secondary text-on-secondary px-4 py-2 rounded font-label-md text-label-md hover:scale-105 transition-transform duration-200 shadow-[0_0_15px_rgba(0,105,113,0.3)]">Book Detail</button>'
        
        if target_string in content:
            content = content.replace(target_string, '')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Removed from {filename}")
        elif target_string_no_newline in content:
            content = content.replace(target_string_no_newline, '')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Removed from {filename}")
