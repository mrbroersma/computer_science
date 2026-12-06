# Slide decks for cs.dmcsemail.org units, in the CFDA unit-slides pattern:
# one deck per unit, three slides per lesson (title, today's goal, wrap up), and a quiz slide.
# A unit file (like g8-u1.py) calls Deck(...), then lesson(...) and quiz(...), then save(path).
# The .pptx goes to a scratch folder (never into this repo) and is uploaded to Drive,
# which converts it to Google Slides.
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE

HEAD, BODY = 'Space Grotesk', 'Inter'

THEMES = {
    # dark: unit title, wrap up and quiz. main: lesson title. bg/card/label/term/ink: goal slide.
    # soft/foot: light text on dark. chip: chips and unlit cells. num: big faded unit number.
    'blue': dict(dark='0F2A4A', main='1F5FA8', bg='F4F7FB', card='E3EDF8', label='1F5FA8',
                 term='154172', ink='1B2A41', soft='D6E2F0', foot='9FB6D2', chip='24406A', num='1C3C63'),
    'green': dict(dark='16361A', main='2E7D32', bg='F5F8F5', card='E5F2E5', label='2E7D32',
                  term='1F5522', ink='1B2A1E', soft='D7EAD8', foot='A3C4A6', chip='2A5530', num='24502A'),
}
YELLOW, GREY = 'F2C14E', '4A5568'
# Grid cells: 1-3 micro:bit LEDs (bright to dim); S start, G goal, X blocked, p path (white), anything else unlit.
GRID_COLORS = {'1': 'FF5A4E', '2': 'B8434A', '3': '6E3448',
               'S': 'F2C14E', 'G': '7BD389', 'X': 'E05A4E', 'p': 'FFFFFF'}


def leds(pattern):
    """A micro:bit picture: 5 strings of '1' (on), '2' (dim), '3' (dimmer) or '.' (off)."""
    return lambda d, s, x, y: d.grid(s, x, y, [row.replace('.', '-') for row in pattern])


def rgb(h):
    return RGBColor.from_string(h)


class Deck:
    def __init__(self, course, unit, unit_title, question, theme='blue', footer='DeMotte Christian School'):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Inches(10), Inches(5.625)
        self.c = THEMES[theme]
        self.course, self.unit, self.unit_title = course, unit, unit_title
        self.unit_foot = f'Unit {unit}: {unit_title}'
        s = self._slide(self.c['dark'])
        self.text(s, 0.6, 1.35, 7, 0.35, f'{course.upper()} · UNIT {unit}', 14, YELLOW, bold=True)
        self.text(s, 0.6, 1.7, 6.6, 1.0, unit_title, 48, 'FFFFFF', bold=True, font=HEAD)
        self.text(s, 0.6, 2.75, 6.2, 0.85, question, 20, self.c['soft'])
        self.text(s, 6.9, 1.9, 2.6, 3.0, str(unit), 200, self.c['num'], bold=True, font=HEAD, align=PP_ALIGN.RIGHT)
        self.text(s, 0.6, 5.0, 8, 0.3, f'{course} · {footer}', 10, self.c['foot'])

    # --- pieces ---------------------------------------------------------------------------
    def _slide(self, bg):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(bg)
        return s

    def text(self, s, x, y, w, h, runs, size, color, bold=False, font=BODY, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, space_below=0, inset=0.05):
        """runs: a string, or a list of paragraphs; each paragraph is a string or a list of
        (text, size, color, bold, font) tuples (missing items fall back to the defaults)."""
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        self._fill(tb.text_frame, runs, size, color, bold, font, align, anchor, space_below, inset)
        return tb

    def box(self, s, x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08):
        sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
        sh.line.fill.background()
        sh.shadow.inherit = False
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            sh.adjustments[0] = radius
        sh.text_frame.text = ''
        return sh

    def _fill(self, tf, runs, size, color, bold, font, align, anchor, space_below, inset):
        tf.word_wrap = True
        tf.auto_size = MSO_AUTO_SIZE.NONE
        tf.vertical_anchor = anchor
        for side in ('left', 'right', 'top', 'bottom'):
            setattr(tf, 'margin_' + side, Inches(inset))
        paras = [runs] if isinstance(runs, str) else runs
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            if space_below:
                p.space_after = Pt(space_below)
            for r in ([para] if isinstance(para, str) else para):
                if isinstance(r, str):
                    r = (r,)
                t, sz, col, b, f = (tuple(r) + (None,) * 5)[:5]
                run = p.add_run()
                run.text = t
                run.font.size = Pt(sz or size)
                run.font.bold = bold if b is None else b
                run.font.name = f or font
                run.font.color.rgb = rgb(col or color)

    def board(self, s, x, y, size=2.5):
        """The dark rounded square every picture sits on."""
        self.box(s, x, y, size, size, self.c['dark'], radius=0.1)

    def grid(self, s, x, y, fills, size=2.5, labels=None):
        """A 5 x 5 grid of rounded cells on a board. fills: 5 strings, one character per cell,
        looked up in GRID_COLORS (unknown characters are unlit). labels: {(row, col): text}."""
        self.board(s, x, y, size)
        cell, gap = 0.3 * size / 2.5, 0.14 * size / 2.5
        inset = (size - 5 * cell - 4 * gap) / 2
        for r, row in enumerate(fills):
            for col, ch in enumerate(row):
                sh = self.box(s, x + inset + col * (cell + gap), y + inset + r * (cell + gap), cell, cell,
                              GRID_COLORS.get(ch, self.c['chip']), radius=0.18)
                if labels and (r, col) in labels:
                    self._fill(sh.text_frame, labels[(r, col)], 10, self.c['dark'], True, BODY,
                               PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 0, 0)

    def label_box(self, s, x, y, w, h, text, shape=MSO_SHAPE.ROUNDED_RECTANGLE, fill='FFFFFF', size=11):
        sh = self.box(s, x, y, w, h, fill, shape=shape, radius=0.15)
        self._fill(sh.text_frame, text, size, self.c['dark'], True, BODY, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 0, 0.02)
        return sh

    def arrow(self, s, x1, y1, x2, y2, color='FFFFFF', head=True):
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        ln.line.color.rgb = rgb(color)
        ln.line.width = Pt(1.75)
        if head:
            el = ln.line._get_or_add_ln()
            tail = etree.SubElement(el, qn('a:tailEnd'))
            tail.set('type', 'triangle')
        return ln

        # --- slides ---------------------------------------------------------------------------
    def lesson(self, n, title, question, setup, build_caption, picture, goal, standards, words,
               wrap, coming_up, build_label='TODAY YOU’LL BUILD'):
        """picture: a function (deck, slide, x, y) that draws a 2.5 inch square picture."""
        c, foot = self.c, f'{self.unit_foot} · Lesson {n}'

        # 1. Title: lesson question, get set up, today you'll build
        s = self._slide(c['main'])
        self.text(s, 0.6, 0.75, 5.6, 0.35, f'UNIT {self.unit} · LESSON {n}', 14, c['card'], bold=True)
        self.text(s, 0.6, 1.1, 5.7, 1.5, title, 40, 'FFFFFF', bold=True, font=HEAD, anchor=MSO_ANCHOR.BOTTOM)
        self.text(s, 0.6, 2.62, 5.6, 0.7, question, 18, c['card'])
        card = self.box(s, 0.6, 3.45, 5.6, 1.35, YELLOW)
        self._fill(card.text_frame, [[('GET SET UP', 12, c['dark'], True)]] +
                   [[(f'{i}   ', 14, c['dark'], True), (step, 14, c['dark'], False)] for i, step in enumerate(setup, 1)],
                   14, c['dark'], False, BODY, PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, 2, 0.18)
        self.text(s, 6.75, 0.75, 2.7, 0.35, build_label, 12, c['card'], bold=True)
        picture(self, s, 6.8, 1.15)
        self.text(s, 6.75, 3.8, 2.7, 0.85, build_caption, 14, 'FFFFFF')
        self.text(s, 0.6, 5.0, 6, 0.3, self.unit_foot, 10, c['foot'])

        # 2. Today's goal, standards and key words
        s = self._slide(c['bg'])
        self.text(s, 0.6, 0.4, 8.8, 0.6, [[(f'LESSON {n}   ', 14, c['label'], True, BODY),
                                            (title, 28, c['ink'], True, HEAD)]], 28, c['ink'],
                  anchor=MSO_ANCHOR.BOTTOM)
        self.text(s, 0.6, 1.2, 4.4, 0.3, 'TODAY’S GOAL', 13, c['label'], bold=True)
        self.text(s, 0.6, 1.5, 4.4, 1.35, goal, 22, c['ink'], bold=True, font=HEAD)
        self.text(s, 0.6, 3.0, 4.4, 0.3, 'STANDARDS', 13, c['label'], bold=True)
        for i, (code, what) in enumerate(standards):
            y = 3.35 + i * 0.82
            self.box(s, 0.6, y + 0.04, 0.05, 0.68, c['label'], shape=MSO_SHAPE.RECTANGLE)
            self.text(s, 0.78, y, 4.2, 0.78, [[(code, 14, c['label'], True)], [(what, 13, GREY, False)]], 13, GREY)
        self.box(s, 5.35, 1.15, 4.1, 3.75, c['card'], radius=0.05)
        self.text(s, 5.6, 1.32, 3.7, 0.3, 'KEY WORDS', 13, c['label'], bold=True)
        paras = []
        for term, meaning in words:
            paras.append([(term, 16, c['term'], True, HEAD)])
            paras.append([(meaning, 13, GREY, False, BODY)])
        tb = self.text(s, 5.6, 1.68, 3.7, 3.1, paras, 13, GREY)
        for i, p in enumerate(tb.text_frame.paragraphs):
            p.space_after = Pt(9 if i % 2 else 0)
        self.text(s, 0.6, 5.0, 6, 0.3, foot, 10, c['label'])

        # 3. Wrap up
        s = self._slide(c['dark'])
        self.text(s, 0.6, 1.3, 8.5, 0.35, f'WRAP UP · LESSON {n}', 14, YELLOW, bold=True)
        self.text(s, 0.6, 1.65, 8.6, 1.5, wrap, 36, 'FFFFFF', bold=True, font=HEAD)
        self.text(s, 0.6, 3.2, 8.6, 0.45, 'Talk it over with your partner, then be ready to share.', 18, c['soft'])
        self.text(s, 0.6, 4.15, 8.6, 0.4, [[('COMING UP   ', 14, YELLOW, True), (coming_up, 14, YELLOW, True)]], 14, YELLOW)
        self.text(s, 0.6, 5.0, 6, 0.3, foot, 10, c['foot'])

    def quiz(self, title, covers, how):
        c = self.c
        s = self._slide(c['dark'])
        self.text(s, 0.6, 1.2, 8.5, 0.35, f'UNIT {self.unit} · QUIZ', 14, YELLOW, bold=True)
        self.text(s, 0.6, 1.55, 8.6, 0.95, title, 48, 'FFFFFF', bold=True, font=HEAD)
        self.text(s, 0.6, 2.5, 8.6, 0.5, covers, 20, c['soft'])
        for i, rule in enumerate(['On your own', 'No notes', 'No AI', 'No talking']):
            chip = self.box(s, 0.6 + i * 2.1, 3.2, 1.9, 0.5, c['chip'], radius=0.25)
            self._fill(chip.text_frame, rule, 14, 'FFFFFF', True, BODY, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 0, 0.05)
        self.text(s, 0.6, 3.95, 8.6, 0.75, how, 16, c['soft'])
        self.text(s, 0.6, 5.0, 6, 0.3, self.unit_foot, 10, c['foot'])

    def save(self, path):
        self.prs.save(path)
