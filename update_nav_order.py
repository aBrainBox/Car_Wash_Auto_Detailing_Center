import os
import re

for filename in os.listdir('.'):
    if not filename.endswith('.html'): continue

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # We want to find the block of:
    # <div class="flex items-center gap-4">
    # <a href="register.html" ...>Sign Up</a>
    # <span ... data-icon="light_mode">light_mode</span>
    # <span ... data-action="toggle_rtl" title="Toggle RTL">translate</span>
    # <span ... menu</span>
    # </div>
    
    # Let's match the three elements:
    # 1. Sign Up button
    # 2. light_mode span
    # 3. toggle_rtl span
    
    # We will use regex to capture them.
    signup_pattern = r'(<a href="register\.html"[^>]*>Sign Up</a>)'
    lightmode_pattern = r'(<span[^>]*data-icon="light_mode">light_mode</span>)'
    # We match "translate" inside the toggle_rtl span and capture the whole tag, we will replace "translate" with "language"
    rtl_pattern = r'(<span[^>]*data-action="toggle_rtl"[^>]*>)\s*translate\s*(</span>)'
    
    # Often they are together. Let's find them if they exist in this order.
    # The regex will be flexible regarding whitespace.
    full_pattern = signup_pattern + r'\s*' + lightmode_pattern + r'\s*' + rtl_pattern

    def repl(m):
        signup = m.group(1)
        lightmode = m.group(2)
        rtl_start = m.group(3)
        rtl_end = m.group(4)
        
        # Build the new RTL span with "language" instead of "translate"
        # Optional: remove ml-2 if present in rtl_start to keep gap uniform
        rtl_start = rtl_start.replace(' ml-2', '')
        # lightmode might need ml-2 removed? It didn't have it in index.html
        lightmode = lightmode.replace(' ml-2', '')
        
        new_rtl = rtl_start + "language" + rtl_end
        
        # New order: lightmode, rtl, signup
        return f"{lightmode}\n{new_rtl}\n{signup}"

    new_content = re.sub(full_pattern, repl, content)
    
    if new_content != content:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filename}")
    else:
        # Maybe it's already updated, or the order is different, or the symbol is already changed.
        pass

