import os
import re

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()
    
# Extract footer from index.html
footer_match = re.search(r'<!-- Footer -->\n<footer.*?</footer>', index_html, re.DOTALL)
if footer_match:
    good_footer = footer_match.group(0)
    print("Found good footer.")

with open('appointment.html', 'r', encoding='utf-8') as f:
    appt_html = f.read()

# Replace footer in appointment.html
new_appt_html = re.sub(r'<footer aria-label="Footer".*?</footer>', good_footer, appt_html, flags=re.DOTALL)

if new_appt_html != appt_html:
    with open('appointment.html', 'w', encoding='utf-8') as f:
        f.write(new_appt_html)
    print("Replaced footer in appointment.html")
else:
    print("No changes needed in appointment.html")
