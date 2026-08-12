import os
import re

for filename in ['signup.html', 'register.html']:
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove navigation and side nav bar
        # We will match from <!-- Navigation --> all the way up to <!-- Blurred Background Image -->
        new_content = re.sub(r'<!-- Navigation -->.*?<!-- Blurred Background Image -->', '<!-- Blurred Background Image -->', content, flags=re.DOTALL)
        
        if content != new_content:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Removed nav from {filename}")
        else:
            print(f"No changes for {filename}")
