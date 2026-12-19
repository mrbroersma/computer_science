"""Build activity guides in the CFDA format (General/AG_design.md) as HTML for Google Docs.

A lesson file (for example g6-u2-l1.py) imports this module, lists the guide's pieces
and calls build(). Run it with python3 -I to write <key>.html next to it, then upload
the HTML to Drive converted to a Google Doc and make it pageless with 0.5 in margins.

Text arguments are HTML: use <b>…</b> for bold and &lt; for a literal <.
"""
import os
import sys

THEMES = {  # main, light, box tint, line, deep. Matches course.js and AG_design.md.
    'blue':   ('#1F5FA8', '#E3EDF8', '#F4F7FB', '#CEDCEC', '#154172'),
    'green':  ('#2E7D32', '#E5F2E5', '#F5F8F5', '#D1E2D2', '#1F5522'),
    'teal':   ('#13807A', '#E0F2F1', '#F3F9F8', '#CBE3E2', '#0D5753'),
    'orange': ('#B5520F', '#FCEBDD', '#FBF6F3', '#EFD9CA', '#7B380A'),
    'purple': ('#5B3FA0', '#EEE8F8', '#F7F5FB', '#D5D0E3', '#3E2A73'),
    'red':    ('#B42B2B', '#F9E3E1', '#FBF4F4', '#EED0D0', '#7A1D1D'),
}
# Chromebook steps, worded the way the teacher checked them in class. Use these in every guide.
SHARE = ('click <b>Share</b> (top of the screen), then <b>Share Project</b>, then <b>Copy</b> '
         'to copy the link')
SCREENSHOT = ('take a screenshot of your blocks: press <b>Ctrl + Shift + Show windows</b> (the key above '
              'the 6) and drag a box around them. Choose <b>Capture</b>')
PASTE = 'press <b>Ctrl + V</b>'


def cap(s):
    return s[0].upper() + s[1:]


CALLOUTS = {  # label: (fill, bar, label color); None means the unit's colors
    'HOW THIS WORKS': None, 'THE BIG IDEA': None, 'WORKED EXAMPLE': None,
    '📌 QUICK REVIEW — study this page for the quiz': ('#EEF1F6', '#1F2A44', '#1F2A44'),
    'DONE EARLY?': ('#EEF1F6', '#1F2A44', '#1F2A44'),
    'CHECK YOURSELF': ('#E8F4EC', '#2E8B57', '#2E8B57'),
    '✅ CHECK YOUR ANSWER': ('#E8F4EC', '#2E8B57', '#2E8B57'),
    '✅ CHECK YOUR ANSWERS': ('#E8F4EC', '#2E8B57', '#2E8B57'),
    'BEFORE YOU FINISH': ('#E8F4EC', '#2E8B57', '#2E8B57'),
    'DID YOU KNOW?': ('#FFF6E0', '#D99A00', '#B07A00'),
    'HEADS UP': ('#FFF6E0', '#D99A00', '#B07A00'),
    'LOCK IN, THEN CHECK': ('#FDECEC', '#C0392B', '#C0392B'),
    'TODAY YOU WILL': None,
    'IF IT DIDN’T WORK': ('#FFF6E0', '#D99A00', '#B07A00'),
    'YOU MAY HAVE SEEN THIS': ('#EEF1F6', '#1F2A44', '#1F2A44'),
}
BLOCKS = 'https://bro.dmcsemail.org/img/blocks/'  # block pictures (General/design/makecode-blocks/render.js)
TAGS = {  # CFDA's AI tags, shown above each question when a guide is made with ai=True (Grade 8)
    'think': '🧠 YOUR OWN THINKING — no AI',
    'gem':   '🤖 USE THE GEM',
    'help':  '✅ AI CAN HELP — answer in your own words',
}
CELL = 'border:0.5pt solid #C9CDD6;padding:5pt'
TABLE = '<table style="width:100%;border-collapse:collapse">'


class Guide:
    def __init__(self, title, grade, unit, unit_title, lesson, question, theme, ai=False):
        self.main, self.light, self.box, self.line, self.deep = THEMES[theme]
        self.out = []
        self.ai = ai
        self.q = 0  # question number, straight through the guide
        self.p('Name: ______________________________ Period: ______ Date: ____________')
        self.out.append(f'<h1 style="font-family:Arial;font-size:24pt;font-weight:bold;color:{self.main};margin:0">{title} — Activity Guide</h1>')
        self.p(f'Grade {grade} · Unit {unit}: {unit_title} · Lesson {lesson} · {question}', color='#4A4F5E')
        if ai:
            self.p('Look for the tag above each question:  🧠 your own thinking, no AI  ·  🤖 use the Gem named in the step  ·  ✅ AI can help, but answer in your own words', size=9, color='#4A4F5E')
        self.title = title

    # Plain pieces
    def p(self, html, size=11, color='#222222', bold=False, italic=False, center=False):
        style = f'font-size:{size}pt;color:{color}' + (';font-weight:bold' if bold else '') + \
            (';font-style:italic' if italic else '') + (';text-align:center' if center else '')
        self.out.append(f'<p style="{style}">{html}</p>')

    def gap(self):
        self.out.append('<p></p>')

    def steps(self, items, start=1):
        # Plain "Step 1." lines like CFDA. HTML lists import with an unclear glyph type.
        # start: keep counting after a question that splits one set of steps.
        for n, i in enumerate(items, start):
            self.p(f'<b>Step {n}.</b> {i}')

    def img(self, name, width=300):
        """A picture from the website's img/blocks folder (name without .png). Drive fetches it on upload."""
        self.out.append(f'<p><img src="{BLOCKS}{name}.png" width="{width}"></p>')

    def block(self, drawer, text, name, width=None):
        """'From <drawer>, drag this block:' and its picture. width in px (default from the picture)."""
        self.p(f'From <b>{drawer}</b>, {text}')
        self.img(name, width or 220)

    # Boxes
    def callout(self, label, lines=(), big=None, bullets=(), checklist=()):
        fill, bar, lab = CALLOUTS[label] or (self.light, self.main, self.main)
        body = [f'<p style="font-size:9pt;font-weight:bold;color:{lab}">{label}</p>']
        if big:
            size = 14 if label == 'THE BIG IDEA' else 12
            color = self.deep if label == 'THE BIG IDEA' else self.main
            body.append(f'<p style="font-size:{size}pt;font-weight:bold;color:{color}">{big}</p>')
        body += [f'<p>{l}</p>' for l in lines]
        if bullets:
            body.append('<ul>' + ''.join(f'<li>{b}</li>' for b in bullets) + '</ul>')
        body += [f'<p>☐ {c}</p>' for c in checklist]
        self.out.append(f'{TABLE}<tr><td style="background-color:{fill};border-left:4pt solid {bar};'
                        f'border-top:none;border-right:none;border-bottom:none;padding:8pt 10pt">{"".join(body)}</td></tr></table>')
        self.gap()

    def banner(self, text):
        self.out.append(f'{TABLE}<tr><td style="background-color:{self.main};border:none;padding:6pt 10pt">'
                        f'<p style="font-size:13pt;font-weight:bold;color:#FFFFFF">{text}</p></td></tr></table>')
        self.gap()

    def tag(self, kind='think'):
        if self.ai:
            self.p(TAGS[kind], size=9, color=self.main, bold=True)

    def number(self, text, tag='think'):
        """A numbered question line with its AI tag, for questions answered in a table. Returns its number."""
        self.q += 1
        self.tag(tag)
        self.p(f'<b>{self.q}.</b> {text}')
        return self.q

    def question(self, text, starter, lines=2, tag='think'):
        """A numbered question with its response box. Returns the question number."""
        self.number(text, tag)
        self.response(starter, lines)
        return self.q

    def response(self, starter, lines=2):
        empty = '<p></p>' * lines
        self.out.append(f'{TABLE}<tr><td style="background-color:{self.box};border:1pt solid {self.line};padding:8pt 10pt">'
                        f'<p style="color:#8A8F99;font-style:italic">{starter}</p>{empty}</td></tr></table>')
        self.gap()

    def table(self, header, rows, size=11, stripe=False, widths=None, fills=None):
        """A data table. Empty strings are cells students fill in. fills maps (row, col) to (fill, text color)."""
        w = lambda i: f';width:{widths[i]}%' if widths else ''
        html = [f'<table style="width:100%;border-collapse:collapse;font-size:{size}pt">']
        if header:
            html.append('<tr>' + ''.join(f'<th style="background-color:#1F2A44;color:#FFFFFF;{CELL};text-align:left{w(i)}">{h}</th>'
                                         for i, h in enumerate(header)) + '</tr>')
        for r, row in enumerate(rows):
            cells = []
            for c, v in enumerate(row):
                fill, color = (fills or {}).get((r, c), (self.light if stripe and r % 2 == 0 else '#FFFFFF', '#222222'))
                cells.append(f'<td style="background-color:{fill};color:{color};{CELL}{w(c)}">{v}</td>')
            html.append('<tr>' + ''.join(cells) + '</tr>')
        self.out.append(''.join(html) + '</table>')
        self.gap()

    def key_words(self, rows):
        self.p('📖 KEY WORDS — study these for the quiz', size=9, color=self.main, bold=True)
        self.table(['Word', 'What it means', 'Example'], [[f'<b>{a}</b>', b, c] for a, b, c in rows],
                   size=10, stripe=True, widths=[20, 45, 35])

    def build(self, key):
        html = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
                f'<title>{self.title} — Activity Guide</title></head>'
                '<body style="font-family:Arial;font-size:11pt;color:#222222">'
                + '\n'.join(self.out) + '</body></html>\n')
        path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), f'{key}.html')
        with open(path, 'w') as f:
            f.write(html)
        print(path)
