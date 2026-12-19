# Draws the sample recess flowchart for the G6 U2 L2 example guide.
from PIL import Image, ImageDraw, ImageFont
W, H = 1000, 980
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f, fb = ImageFont.truetype(F, 34), ImageFont.truetype(FB, 34)
INK, GREEN, PALE = '#1F2A44', '#2E8B57', '#E8F4EC'
def text(cx, cy, s, font=f, fill=INK):
    lines = s.split('\n'); h = 42
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=font); d.text((cx - w/2, cy - h*len(lines)/2 + i*h), ln, font=font, fill=fill)
def arrow(x1, y1, x2, y2):
    d.line((x1, y1, x2, y2), fill=INK, width=5)
    import math; a = math.atan2(y2-y1, x2-x1); L = 22
    d.polygon([(x2, y2), (x2 - L*math.cos(a-0.45), y2 - L*math.sin(a-0.45)), (x2 - L*math.cos(a+0.45), y2 - L*math.sin(a+0.45))], fill=INK)
# Start
d.ellipse((380, 30, 620, 130), fill=PALE, outline=GREEN, width=5); text(500, 80, 'Start', fb)
arrow(500, 130, 500, 205)
# Decision
d.polygon([(500, 205), (720, 345), (500, 485), (280, 345)], fill='#FFF4CC', outline='#C9A100', width=5); text(500, 345, 'Is it\nraining?', fb)
# Branches
d.line((280, 345, 200, 345), fill=INK, width=5); d.line((200, 345, 200, 560), fill=INK, width=5); arrow(200, 560, 200, 600)
d.line((720, 345, 800, 345), fill=INK, width=5); d.line((800, 345, 800, 560), fill=INK, width=5); arrow(800, 560, 800, 600)
text(150, 300, 'Yes', fb, GREEN); text(850, 300, 'No', fb, '#B03A2E')
# Activities
d.rectangle((40, 600, 360, 740), fill='white', outline=INK, width=5); text(200, 670, 'Play board\ngames inside')
d.rectangle((640, 600, 960, 740), fill='white', outline=INK, width=5); text(800, 670, 'Play soccer\non the field')
# To End
d.line((200, 740, 200, 800), fill=INK, width=5); d.line((800, 740, 800, 800), fill=INK, width=5)
d.line((200, 800, 800, 800), fill=INK, width=5); arrow(500, 800, 500, 850)
d.ellipse((380, 850, 620, 950), fill=PALE, outline=GREEN, width=5); text(500, 900, 'End', fb)
im.save('g6-u2-l2-flowchart.png', optimize=True)
