"""Cover of a clay film. cover.py <frames folder> <timeline> <picture number> <series name> <out.jpg>"""
import sys; FD, TL, n, name, out = sys.argv[1:6]; sys.argv = ['comp', FD, TL, '-', '-']
import comp
from PIL import ImageDraw
im = comp.frame(int(n), cover=True); d = ImageDraw.Draw(im); d.rounded_rectangle((60, 1430, 1020, 1560), 34, fill=(139, 28, 26)); f = comp.font(comp.BIG, 70)
d.text((540, 1493), name.upper(), font=f, fill=(255, 240, 214), anchor='mm', stroke_width=2, stroke_fill=(24, 13, 8)); im.save(out, quality=93)
