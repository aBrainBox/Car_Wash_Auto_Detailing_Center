import os
import re

aos_css = '\n<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">\n'
aos_js = '\n<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>\n<script>\n  AOS.init({\n    duration: 800,\n    once: true,\n  });\n</script>\n'

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        changed = False

        if 'aos.css' not in content and 'aos.js' not in content:
            # Insert AOS CSS before </head>
            content = re.sub(r'</head>', f'{aos_css}</head>', content, flags=re.IGNORECASE)
            
            # Insert AOS JS before </body>
            content = re.sub(r'</body>', f'{aos_js}</body>', content, flags=re.IGNORECASE)
            changed = True

        def replace_section(match):
            tag = match.group(0)
            if 'data-aos=' not in tag:
                # insert data-aos right after the tag name
                return re.sub(r'<section\b', '<section data-aos="fade-up"', tag, flags=re.IGNORECASE)
            return tag

        new_content = re.sub(r'<section\b[^>]*>', replace_section, content, flags=re.IGNORECASE)
        
        if new_content != content:
            content = new_content
            changed = True

        if changed:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Updated {filename}")
        else:
            print(f"No changes needed for {filename}")
