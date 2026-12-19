# Grade 6 · Unit 1 project: New Student Survival Guide. Build: python3 -I g6-u1-project.py
# Built on purpose as plain text: students add the Title/Heading styles, lists and table in Lesson 4.
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g6-u1-project.html')
BLUE = '#1F5FA8'

def p(t, color='#222222', size=11, italic=False):
    st = f'font-family:Arial;font-size:{size}pt;color:{color};margin:0 0 6pt 0'
    if italic: st += ';font-style:italic'
    return f'<p style="{st}">{t}</p>'

sections = [
    ('Section 1 — Logging In and Staying Safe', 'Lesson 2', 'Write 3 to 5 tips: how to make a strong passphrase, how to protect the Chromebook, and one school rule to know.'),
    ('Section 2 — Organizing Your Drive', 'Lesson 3', 'Write numbered steps to make a 6th Grade CS folder, and explain how to find a lost file with search.'),
    ('Section 3 — Make It Readable', 'Lesson 4', 'Add a table of four keyboard shortcuts a new student should know, and what each one does.'),
    ('Section 4 — Show, Don’t Tell', 'Lesson 5', 'Add at least two cropped screenshots. Put a bold label above each one and a caption with a step number under it.'),
    ('Section 5 — Using Pictures Fairly', 'Lesson 6', 'Add a Creative Commons picture with a full credit (creator, source, license). Explain how to find pictures you are allowed to use.'),
    ('Section 6 — Fix It Yourself', 'Lesson 7', 'Add a fix-it checklist with at least four steps, easiest first. Explain how to describe a problem: what I did, what I expected, what happened.'),
]

out = [p('Name: ______________________________ Period: ______'),
       p('Grade 6 · Unit 1: Digital Launch · Unit project', color='#4A4F5E', size=10),
       f'<table style="width:100%;border-collapse:collapse"><tr><td style="border:0.5pt solid #CEDCEC;background:#E3EDF8;padding:8pt">'
       + p(f'<b style="color:{BLUE}">ABOUT THIS PROJECT</b>')
       + p('A new student is joining our class in the middle of the year. They missed Unit 1. You are writing the guide that helps them catch up on day one.')
       + p('You will add one section after each lesson. The gray notes tell you what goes in each section. Delete each gray note when you replace it with your own work.')
       + p('Don’t worry that this page looks plain. In Lesson 4 you will turn the lines below into a title and headings.')
       + '</td></tr></table>',
       p(''),
       p('New Student Survival Guide'),
       p('Written by: (your name)'),
       p('')]
for h, lesson, note in sections:
    out += [p(h), p(f'[{lesson}] {note}', color='#6B7280', italic=True), p('')]

with open(OUT, 'w') as f:
    f.write('<html><head><meta charset="utf-8"></head><body>' + ''.join(out) + '</body></html>')
print(OUT)
