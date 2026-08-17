import os

for filename in os.listdir('.'):
    if not filename.endswith('.html'): continue

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = content.replace('<span class="material-symbols-outlined">translate</span>', '<span class="material-symbols-outlined">language</span>')

    if new_content != content:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filename}")
