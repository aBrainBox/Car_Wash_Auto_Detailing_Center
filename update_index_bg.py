import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace everything from <!-- STITCH_SHADER_START:ANIMATION_33 ... to <!-- STITCH_SHADER_END:ANIMATION_33 -->
pattern = r'<!-- STITCH_SHADER_START:ANIMATION_33.*?<!-- STITCH_SHADER_END:ANIMATION_33 -->'
replacement = """<div class="absolute inset-0 z-0 animate-[kenburns_20s_ease-out_infinite_alternate]" style="background-image: url('hero_bg.png'); background-size: cover; background-position: center;">
<div class="absolute inset-0 bg-gradient-to-r from-background via-background/80 to-transparent dark:from-on-background dark:via-[#001b3e]/80 dark:to-transparent"></div>
</div>"""

new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated index.html background.")
