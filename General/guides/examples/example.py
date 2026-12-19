"""Build a filled-in EXAMPLE of a guide by re-running its build script with sample answers.
Usage from a per-lesson example script: run_example('g6-u2-l2', answers=[...], tables={first header: rows}, img='...png')."""
import os, sys, base64, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import guide

ANS = '#1565C0'   # example answers are blue so they stand out from the guide's own text

def ans(html):
    return f'<span style="color:{ANS}">{html}</span>'

def img_tag(png, width=360):
    b64 = base64.b64encode(open(os.path.join(HERE, png), 'rb').read()).decode()
    return f'<img src="data:image/png;base64,{b64}" width="{width}">'

def run_example(key, answers, tables=None, note=None):
    queue = list(answers)
    tables = tables or {}
    Base = guide.Guide

    class Example(Base):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            self.out.append(
                f'<table style="width:100%;border-collapse:collapse"><tr><td style="background-color:#E3EDF8;border-left:5pt solid {ANS};padding:8pt 10pt">'
                f'<p style="color:{ANS};font-weight:bold;font-size:12pt">EXAMPLE — what a finished guide can look like</p>'
                f'<p>{note or "The blue answers are one good way to do it. Yours will use your own ideas and words."}</p></td></tr></table>')
            self.gap()

        def response(self, starter, lines=2):
            a = queue.pop(0) if queue else ''
            self.out.append(f'{guide.TABLE}<tr><td style="background-color:{self.box};border:1pt solid {self.line};padding:8pt 10pt">'
                            f'<p style="color:#8A8F99;font-style:italic">{starter}</p><p>{ans(a)}</p></td></tr></table>')
            self.gap()

        def table(self, header, rows, *a, **k):
            fill = tables.get(header[0] if header else None)
            if fill:
                rows = [[c if c else ans(fill[r][i]) for i, c in enumerate(row)] for r, row in enumerate(rows)]
            return super().table(header, rows, *a, **k)

        def build(self, _key):
            sys.argv[0] = os.path.join(HERE, 'x.py')
            return super().build(key + '-example')

    guide.Guide = Example
    runpy.run_path(os.path.join(os.path.dirname(HERE), key + '.py'), run_name='__main__')
    assert not queue, f'{len(queue)} answers left over'
