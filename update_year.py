import os
import glob

# Get all HTML files in the current directory
html_files = glob.glob('*.html')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Replace the year in the footer string
    new_content = content.replace('© 2024', '© 2026')
    
    # Write the changes back to the file if any replacements were made
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated year in {filepath}")
    else:
        print(f"No changes needed in {filepath}")
